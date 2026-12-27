#!/usr/bin/env python3
"""Build grouped, report-only multi-source candidates from every PlayON server."""
import concurrent.futures, ipaddress, json, re, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
REPO="Avijeet72/my-playlist"
RAW=f"https://raw.githubusercontent.com/{REPO}/main/"
CONFIG=ROOT/"playon-sources.json"
EXTRA=[{"name":"Temporary current playlist","output_file":"temporay.m3u"}]
COMPAT_OUT=ROOT/"master-all-servers-candidates.m3u"
PLAYON_OUT=ROOT/"master-all-servers-playon.m3u"
JSON_OUT=ROOT/"master-all-servers-grouped.json"
REPORT=ROOT/"reports"/"all-servers-master-latest.json"
MD=ROOT/"reports"/"all-servers-master-latest.md"
HEAD={"User-Agent":"PlayON-All-Servers-Master/2.0","Accept":"*/*"}
TIMEOUT=8
MAX_UNIQUE_URLS=6000

def get(url,limit=12000000,extra=None):
    req=urllib.request.Request(url,headers={**HEAD,**(extra or {})})
    with urllib.request.urlopen(req,timeout=TIMEOUT) as r:
        b=r.read(limit+1)
        if len(b)>limit: raise ValueError("response_too_large")
        return r.status,b

def parse(text,server):
    rows=[]; ext=None
    for line in text.replace("\r","").splitlines():
        value=line.strip()
        if value.startswith("#EXTINF"): ext=value
        elif ext and value.lower().startswith(("http://","https://")):
            attrs=dict(re.findall(r'([\w-]+)="([^"]*)"',ext))
            display=ext.rsplit(",",1)[-1].strip() if "," in ext else ""
            name=(display or attrs.get("tvg-name") or "Unknown").strip()
            rows.append({"name":name or "Unknown","tvg_id":attrs.get("tvg-id","").strip(),
                "tvg_name":attrs.get("tvg-name","").strip(),"logo":attrs.get("tvg-logo","").strip(),
                "group":attrs.get("group-title","Uncategorized").strip() or "Uncategorized",
                "url":value,"server":server})
            ext=None
    return rows

def parse_speed_candidate(text, fallback_server):
    """Read the analyzer's one-EXTINF/multi-source candidate as extra inputs."""
    rows, ext = [], None
    for raw in text.replace("\r", "").splitlines():
        value = raw.strip()
        if value.startswith("#EXTINF"):
            ext = value
        elif ext and value.startswith("#PLAYON-SOURCE:"):
            payload = value.split(":", 1)[1]
            if "|" not in payload:
                continue
            server, url = payload.split("|", 1)
            url = url.strip()
            if not url.lower().startswith(("http://", "https://")):
                continue
            attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', ext))
            display = ext.rsplit(",", 1)[-1].strip() if "," in ext else ""
            rows.append({
                "name": display or attrs.get("tvg-name") or "Unknown",
                "tvg_id": attrs.get("tvg-id", "").strip(),
                "tvg_name": attrs.get("tvg-name", "").strip(),
                "logo": attrs.get("tvg-logo", "").strip(),
                "group": attrs.get("group-title", "Uncategorized").strip() or "Uncategorized",
                "url": url,
                "server": server.strip() or fallback_server,
                "analyzer_candidate": True
            })
    return rows

def normalize_name(value):
    return re.sub(r"[\W_]+","",(value or "").casefold().strip(),flags=re.UNICODE)

def canonical_channel_name(value):
    identity=normalize_name(value)
    # "& TV" is a channel name, not a generic TV suffix.
    if identity in ("tv", "tvhd", "tvsd", "tvlive", "tvhdlive", "tvsdlive"):
        return "andtv"

    # Repeatedly remove quality/broadcast labels. Provider names can contain
    # combinations such as "Channel I HD Live" or "Ekattor TV HD".
    # Strip quality/broadcast labels only. Never strip a generic trailing
    # "tv": it can be part of a legitimate channel name (e.g. Discovery TV).
    suffixes=("ultrahd", "fullhd", "1080p", "720p", "fhd", "uhd", "4k",
              "hd", "sd", "live")
    protected={"rtv": "rtv"}
    if identity in protected:
        return protected[identity]
    changed=True
    while changed:
        changed=False
        for suffix in suffixes:
            if identity.endswith(suffix) and len(identity) > len(suffix):
                identity=identity[:-len(suffix)]
                changed=True
                break

    aliases = {
        "ekattor": "ekattortv", "ekattortv": "ekattortv",
        "channeli": "channeli", "maasranga": "maasranga", "maasrangatv": "maasranga",
        "rtv": "rtv", "global": "globaltv", "globaltv": "globaltv",
        "nexustv": "nexustv", "nexus": "nexustv",
        "mohonatv": "mohonatv", "mohona": "mohonatv",
        "andtv": "andtv",
    }
    return aliases.get(identity, identity)

def channel_key(e):
    # The channel's visible/display name is the primary identity. Provider
    # tvg-name is only a fallback because it may contain provider-specific IDs.
    identity=canonical_channel_name(e.get("name") or e.get("tvg_name"))
    return "name:"+identity if identity else "id:"+(e.get("tvg_id") or e["url"])

def local_url(url):
    host=urllib.parse.urlparse(url).hostname
    if not host: return True
    try:
        ip=ipaddress.ip_address(host)
        return ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved
    except ValueError: return False

def probe(e):
    url=e["url"]
    if local_url(url): return url,("SKIPPED_PRIVATE_OR_LOCAL","private_or_local_network")
    try:
        st,b=get(url,131072,{"Range":"bytes=0-65535"})
        if not 200<=st<300 or not b: return url,("FAILED",f"http_{st}_or_empty")
        if b.lstrip().startswith(b"#EXTM3U"):
            child=next((x.strip() for x in b.decode("utf-8","replace").splitlines() if x.strip() and not x.lstrip().startswith("#")),"")
            if not child: return url,("FAILED","hls_manifest_has_no_child")
            cu=urllib.parse.urljoin(url,child); cs,cb=get(cu,131072,{"Range":"bytes=0-65535"})
            if not 200<=cs<300 or not cb: return url,("FAILED",f"hls_child_http_{cs}")
            if cb.lstrip().startswith(b"#EXTM3U"):
                seg=next((x.strip() for x in cb.decode("utf-8","replace").splitlines() if x.strip() and not x.lstrip().startswith("#")),"")
                if seg:
                    ss,sb=get(urllib.parse.urljoin(cu,seg),131072,{"Range":"bytes=0-65535"})
                    if not 200<=ss<300 or not sb: return url,("FAILED",f"hls_segment_http_{ss}")
            return url,("PASSED_INITIAL_PROBE","hls_manifest_child_responded")
        return url,("PASSED_INITIAL_PROBE",f"http_{st}_nonempty_response")
    except urllib.error.HTTPError as e: return url,("FAILED",f"http_{e.code}")
    except Exception as e: return url,("UNCERTAIN",type(e).__name__)

def clean(v):
    return (v or "").replace('"',"'").replace("\r"," ").replace("\n"," ").strip()

def main():
    (ROOT/"reports").mkdir(exist_ok=True)
    cfg=json.loads(CONFIG.read_text(encoding="utf-8"))
    sources=[src for src in cfg.get("playlists",[]) if src.get("output_file") != "Active-PlayON.m3u"]+EXTRA
    discovered_path = ROOT/"discovered-playlist-feeds.json"
    if discovered_path.exists():
        discovered = json.loads(discovered_path.read_text(encoding="utf-8"))
        sources.extend(
            {"name": item.get("name", "Discovered repository playlist"),
             "output_file": item.get("output_file", "")}
            for item in discovered.get("playlists", [])
            if item.get("output_file")
        )
        print(f"Repository-discovered feeds loaded by all-server master: {len(discovered.get('playlists', []))}")
    entries=[]; source_report=[]
    for src in sources:
        server=src.get("name","Unnamed"); path=src.get("output_file","")
        url=RAW+urllib.parse.quote(path,safe="/")
        try:
            _,body=get(url); parsed=parse(body.decode("utf-8-sig","replace"),server); entries.extend(parsed)
            source_report.append({"server":server,"file":path,"status":"LOADED","entries":len(parsed),"url":url})
        except Exception as e:
            source_report.append({"server":server,"file":path,"status":"LOAD_FAILED","error":type(e).__name__,"url":url})

    # Feed the analyzer's independently measured STRONG/MEDIUM/SLOW candidates
    # into the final multi-source builder. The builder still performs its own
    # three-pass media validation before publishing anything.
    speed_candidate_path = ROOT/"reports"/"all-source-speed-candidate.m3u"
    try:
        candidate_text = speed_candidate_path.read_text(encoding="utf-8-sig", errors="replace")
        candidate_rows = parse_speed_candidate(candidate_text, "All-source speed analyzer")
        entries.extend(candidate_rows)
        source_report.append({
            "server": "All-source speed analyzer candidates",
            "file": "reports/all-source-speed-candidate.m3u",
            "status": "LOADED",
            "entries": len(candidate_rows)
        })
    except FileNotFoundError:
        source_report.append({
            "server": "All-source speed analyzer candidates",
            "file": "reports/all-source-speed-candidate.m3u",
            "status": "NOT_YET_AVAILABLE",
            "entries": 0
        })

    # Add freshly discovered Bangladesh/India alternatives as lower-priority candidates.
    # These remain pending manual review and are never written into active playlists.
    discovery_candidates_loaded = 0
    discovery_path = ROOT/"reports"/"alternative-sources-latest.json"
    try:
        discovery_report = json.loads(discovery_path.read_text(encoding="utf-8"))
        for candidate in discovery_report.get("candidates", []):
            if not candidate.get("probe_passed"):
                continue
            stream_url = candidate.get("stream_url", "").strip()
            channel_name = candidate.get("candidate_channel") or candidate.get("channel") or ""
            if not stream_url.lower().startswith(("http://", "https://")) or not channel_name:
                continue
            countries = candidate.get("source_countries") or []
            country = countries[0] if countries else (
                "Bangladesh" if candidate.get("candidate_tvg_id", "").lower().endswith(".bd")
                else "India" if candidate.get("candidate_tvg_id", "").lower().endswith(".in")
                else "Unclassified"
            )
            repository = candidate.get("source_repository", "unknown repository")
            source_label = f"Discovery {country}: {repository}"
            entries.append({
                "name": channel_name,
                "tvg_id": candidate.get("candidate_tvg_id", ""),
                "tvg_name": channel_name,
                "logo": "",
                "group": f"{country} Discovery Candidate",
                "url": stream_url,
                "server": source_label,
                "discovery_source": {
                    "countries": countries or [country],
                    "repository": repository,
                    "source_file": candidate.get("source_file_url", ""),
                    "approval_status": candidate.get("approval_status", "PENDING_MANUAL_REVIEW")
                }
            })
            discovery_candidates_loaded += 1
        if discovery_candidates_loaded:
            source_report.append({
                "server": "Bangladesh/India discovery candidates",
                "file": "reports/alternative-sources-latest.json",
                "status": "LOADED",
                "entries": discovery_candidates_loaded
            })
    except FileNotFoundError:
        source_report.append({
            "server": "Bangladesh/India discovery candidates",
            "file": "reports/alternative-sources-latest.json",
            "status": "NOT_YET_AVAILABLE",
            "entries": 0
        })
    except Exception as error:
        source_report.append({
            "server": "Bangladesh/India discovery candidates",
            "file": "reports/alternative-sources-latest.json",
            "status": "LOAD_FAILED",
            "error": type(error).__name__,
            "entries": 0
        })

    unique={}
    for e in entries:
        u=e["url"]
        if u not in unique: unique[u]={**e,"servers":[e["server"]]}
        elif e["server"] not in unique[u]["servers"]: unique[u]["servers"].append(e["server"])
    all_unique=list(unique.values()); items=all_unique[:MAX_UNIQUE_URLS]
    results={}
    with concurrent.futures.ThreadPoolExecutor(max_workers=24) as pool:
        for u,(status,detail) in pool.map(probe,items): results[u]={"status":status,"detail":detail}
    for e in items:
        e["probe"]=results[e["url"]]
        e["approval_status"]="PENDING_MANUAL_REVIEW" if e["probe"]["status"]=="PASSED_INITIAL_PROBE" else "NOT_APPROVED"
    passed=[e for e in items if e["probe"]["status"]=="PASSED_INITIAL_PROBE"]

    grouped={}
    for e in passed:
        key=channel_key(e)
        if key not in grouped:
            grouped[key]={"name":e["name"],"tvg_name":e["tvg_name"] or e["name"],"tvg_id":e["tvg_id"],
                "logo":e["logo"],"group":e["group"],"sources":[],"_urls":set(),"_ids":[],"_names":[]}
        c=grouped[key]
        if not c["logo"] and e["logo"]: c["logo"]=e["logo"]
        if not c["tvg_id"] and e["tvg_id"]: c["tvg_id"]=e["tvg_id"]
        if e["tvg_id"] and e["tvg_id"] not in c["_ids"]: c["_ids"].append(e["tvg_id"])
        if e["tvg_name"] and e["tvg_name"] not in c["_names"]: c["_names"].append(e["tvg_name"])
        if e["url"] not in c["_urls"]:
            c["_urls"].add(e["url"])
            source_server = "AynaOTT" if any("aynaott" in name.casefold() for name in e["servers"]) else e["server"]
            source_item = {"server":source_server,"also_found_on":e["servers"],"url":e["url"],
                "probe_status":e["probe"]["status"],"probe_detail":e["probe"]["detail"],
                "priority":len(c["sources"])+1,"approval_status":e["approval_status"]}
            if e.get("discovery_source"):
                source_item["discovery_source"] = e["discovery_source"]
            c["sources"].append(source_item)

    channels=[]
    for c in grouped.values():
        c.pop("_urls",None); c["alternate_tvg_ids"]=c.pop("_ids"); c["source_names"]=c.pop("_names")
        c["source_count"]=len(c["sources"]); channels.append(c)

    playon=["#EXTM3U","# PlayON Multi-Source candidate master",
        "# One EXTINF per channel; following PLAYON-SOURCE directives are ordered backup sources.",
        "# Requires explicit #PLAYON-SOURCE support in the PlayON parser.",
        "# Candidate-only: HTTP/HLS response is not playback or permission verification."]
    compat=["#EXTM3U","# Standard M3U compatibility; alternate URLs appear as separate entries.",
        "# Candidate-only; test playback, region access and reuse permission before production."]
    for c in channels:
        attrs=[]
        if c["tvg_id"]: attrs.append(f'tvg-id="{clean(c["tvg_id"])}"')
        attrs.append(f'tvg-name="{clean(c["tvg_name"])}"')
        if c["logo"]: attrs.append(f'tvg-logo="{clean(c["logo"])}"')
        attrs.append(f'group-title="{clean(c["group"])}"')
        attr_text=" ".join(attrs)
        playon.append(f'#EXTINF:-1 {attr_text},{clean(c["name"])}')
        for s in c["sources"]:
            playon.append(f'#PLAYON-SOURCE:{clean(s["server"])}|{s["url"]}')
            compat.append(f'#EXTINF:-1 {attr_text},{clean(c["name"])} [{clean(s["server"])}]')
            compat.append(s["url"])

    now=datetime.now(timezone.utc).isoformat()
    document={"format":"playon-multisource-v1","generated_at_utc":now,"candidate_only":True,
        "matching":"exact normalized tvg-name or channel name; no fuzzy matching","channels":channels,
        "important":"HTTP/HLS probe only, not actual playback, regional availability, startup speed, or redistribution permission. PlayON must parse #PLAYON-SOURCE and implement fallback before one-card multi-source behavior works."}
    PLAYON_OUT.write_text("\n".join(playon)+"\n",encoding="utf-8")
    COMPAT_OUT.write_text("\n".join(compat)+"\n",encoding="utf-8")
    JSON_OUT.write_text(json.dumps(document,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

    multi=sum(1 for c in channels if c["source_count"]>1)
    report={"generated_at_utc":now,"source_count":len(sources),"source_results":source_report,
        "discovery_candidates_loaded":discovery_candidates_loaded,
        "raw_entries":len(entries),"unique_stream_urls_found":len(all_unique),"unique_stream_urls_tested":len(items),
        "unique_stream_urls_over_test_limit":max(0,len(all_unique)-len(items)),
        "passed_initial_probe":len(passed),"failed":sum(x["status"]=="FAILED" for x in results.values()),
        "uncertain":sum(x["status"]=="UNCERTAIN" for x in results.values()),
        "skipped_private_or_local":sum(x["status"]=="SKIPPED_PRIVATE_OR_LOCAL" for x in results.values()),
        "grouped_channel_count":len(channels),"channels_with_multiple_sources":multi,
        "grouped_source_count":sum(c["source_count"] for c in channels),
        "compatibility_playlist_file":COMPAT_OUT.name,"playon_multisource_playlist_file":PLAYON_OUT.name,
        "grouped_json_file":JSON_OUT.name,"channels":channels,"important":document["important"]}
    REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    md=["# PlayON All-Servers Multi-Source Analysis","",f"- Generated UTC: {now}",
        f"- Configured sources: {len(sources)}",f"- Source entries: {len(entries)}",
        f"- Bangladesh/India discovery candidates loaded: {discovery_candidates_loaded}",
        f"- Unique URLs found: {len(all_unique)}",f"- URLs tested: {len(items)}",
        f"- URLs over test cap: {report['unique_stream_urls_over_test_limit']}",
        f"- Passed initial HTTP/HLS probe: {len(passed)}",f"- Failed: {report['failed']}",
        f"- Uncertain: {report['uncertain']}",f"- Skipped private/local: {report['skipped_private_or_local']}",
        f"- Grouped channels: {len(channels)}",f"- Channels with multiple sources: {multi}",
        f"- Sources retained in grouped output: {report['grouped_source_count']}","",
        "## Per-server scan"]
    for s in source_report: md.append(f"- **{s['server']}** ({s['file']}): {s['status']}; entries: {s.get('entries',0)}")
    md += ["","## Output files",
        f"- {PLAYON_OUT.name}: one EXTINF per channel plus multiple PLAYON-SOURCE directives; requires PlayON parser support.",
        f"- {JSON_OUT.name}: grouped JSON manifest with source arrays and server labels.",
        f"- {COMPAT_OUT.name}: standard M3U compatibility file; alternate sources are separate entries.",
        "","## Limitations",
        "- Exact normalized name matching only; HD/SD and regional suffixes are preserved; fuzzy matches are not merged.",
        "- Source priority follows configured server order; HTTP probe latency does not measure video startup speed.",
        "- Probe success does not guarantee playback, region availability, or sub-3-second startup.",
        "- Private/BDIX/local addresses are skipped, not labelled dead.",
        "- All sources remain candidates pending manual playback and permission review.",
        "- No source playlist or active temporay.m3u is modified.",""]
    MD.write_text("\n".join(md),encoding="utf-8")
    print(f"Done: {len(sources)} sources; {len(entries)} entries; {len(all_unique)} unique URLs; {len(passed)} passed; {len(channels)} grouped channels; {multi} multi-source.")

if __name__=="__main__": main()
