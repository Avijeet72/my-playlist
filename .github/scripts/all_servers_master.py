#!/usr/bin/env python3
"""Report-only master candidate builder for every configured PlayON server."""
import concurrent.futures, ipaddress, json, re, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
REPO="Avijeet72/my-playlist"
RAW=f"https://raw.githubusercontent.com/{REPO}/main/"
CONFIG=ROOT/"playon-sources.json"
EXTRA=[{"name":"Temporary current playlist","output_file":"temporay.m3u"}]
OUT=ROOT/"master-all-servers-candidates.m3u"
REPORT=ROOT/"reports"/"all-servers-master-latest.json"
MD=ROOT/"reports"/"all-servers-master-latest.md"
HEAD={"User-Agent":"PlayON-All-Servers-Master/1.0","Accept":"*/*"}
TIMEOUT=8

def get(url, limit=12000000, extra=None):
    req=urllib.request.Request(url,headers={**HEAD,**(extra or {})})
    with urllib.request.urlopen(req,timeout=TIMEOUT) as r:
        b=r.read(limit+1)
        if len(b)>limit: raise ValueError("response_too_large")
        return r.status,b

def parse(text,server):
    out=[]; ext=None
    for line in text.replace("\\r","").splitlines():
        s=line.strip()
        if s.startswith("#EXTINF"): ext=s
        elif ext and s.lower().startswith(("http://","https://")):
            a=dict(re.findall(r'([\w-]+)="([^"]*)"',ext))
            name=ext.rsplit(",",1)[-1].strip() if "," in ext else a.get("tvg-name","Unknown")
            out.append({"name":name or "Unknown","tvg_id":a.get("tvg-id",""),"tvg_name":a.get("tvg-name",""),"logo":a.get("tvg-logo",""),"group":a.get("group-title","Uncategorized"),"url":s,"server":server})
            ext=None
    return out

def local_url(url):
    host=urllib.parse.urlparse(url).hostname
    if not host: return True
    try:
        ip=ipaddress.ip_address(host)
        return ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved
    except ValueError: return False

def probe(e):
    u=e["url"]
    if local_url(u): return u,("SKIPPED_PRIVATE_OR_LOCAL","private_or_local_network")
    try:
        st,b=get(u,131072,{"Range":"bytes=0-65535"})
        if not 200<=st<300 or not b: return u,("FAILED",f"http_{st}_or_empty")
        if b.lstrip().startswith(b"#EXTM3U"):
            child=next((x.strip() for x in b.decode("utf-8","replace").splitlines() if x.strip() and not x.lstrip().startswith("#")),"")
            if not child: return u,("FAILED","hls_manifest_has_no_child")
            cu=urllib.parse.urljoin(u,child); cs,cb=get(cu,131072,{"Range":"bytes=0-65535"})
            if not 200<=cs<300 or not cb: return u,("FAILED",f"hls_child_http_{cs}")
            if cb.lstrip().startswith(b"#EXTM3U"):
                seg=next((x.strip() for x in cb.decode("utf-8","replace").splitlines() if x.strip() and not x.lstrip().startswith("#")),"")
                if seg:
                    ss,sb=get(urllib.parse.urljoin(cu,seg),131072,{"Range":"bytes=0-65535"})
                    if not 200<=ss<300 or not sb: return u,("FAILED",f"hls_segment_http_{ss}")
            return u,("PASSED_INITIAL_PROBE","hls_manifest_child_responded")
        return u,("PASSED_INITIAL_PROBE",f"http_{st}_nonempty_response")
    except urllib.error.HTTPError as e: return u,("FAILED",f"http_{e.code}")
    except Exception as e: return u,("UNCERTAIN",type(e).__name__)

def main():
    (ROOT/"reports").mkdir(exist_ok=True)
    cfg=json.loads(CONFIG.read_text(encoding="utf-8"))
    sources=list(cfg.get("playlists",[]))+EXTRA
    entries=[]; source_report=[]
    for src in sources:
        name=src.get("name","Unnamed"); path=src.get("output_file","")
        url=RAW+urllib.parse.quote(path,safe="/")
        try:
            _,body=get(url)
            rows=parse(body.decode("utf-8-sig","replace"),name); entries.extend(rows)
            source_report.append({"server":name,"file":path,"status":"LOADED","entries":len(rows),"url":url})
        except Exception as e:
            source_report.append({"server":name,"file":path,"status":"LOAD_FAILED","error":type(e).__name__,"url":url})
    unique={}
    for e in entries:
        if e["url"] not in unique: unique[e["url"]]={**e,"servers":[e["server"]]}
        elif e["server"] not in unique[e["url"]]["servers"]: unique[e["url"]]["servers"].append(e["server"])
    items=list(unique.values())[:2500]; results={}
    with concurrent.futures.ThreadPoolExecutor(max_workers=24) as pool:
        for u,(status,detail) in pool.map(probe,items): results[u]={"status":status,"detail":detail}
    passed=[e for e in items if results[e["url"]]["status"]=="PASSED_INITIAL_PROBE"]
    for e in items:
        e["probe"]=results[e["url"]]
        e["approval_status"]="PENDING_MANUAL_REVIEW" if e["probe"]["status"]=="PASSED_INITIAL_PROBE" else "NOT_APPROVED"
    now=datetime.now(timezone.utc).isoformat()
    lines=["#EXTM3U","# PlayON all-server candidate master playlist","# Candidate-only; initial HTTP/HLS response is not proof of playback or reuse permission."]
    for e in passed:
        def clean(v): return (v or "").replace('"',"'")
        attrs=[]
        if e["tvg_id"]: attrs.append(f'tvg-id="{clean(e["tvg_id"])}"')
        attrs.append(f'tvg-name="{clean(e["tvg_name"] or e["name"])}"')
        if e["logo"]: attrs.append(f'tvg-logo="{clean(e["logo"])}"')
        attrs.append(f'group-title="{clean(e["group"])}"')
        lines.append("#PLAYON-SOURCE: "+", ".join(e["servers"]))
        lines.append(f'#EXTINF:-1 {" ".join(attrs)},{e["name"]}')
        lines.append(e["url"])
    OUT.write_text("\\n".join(lines)+"\\n",encoding="utf-8")
    report={"generated_at_utc":now,"source_count":len(sources),"source_results":source_report,"raw_entries":len(entries),"unique_stream_urls":len(items),"passed_initial_probe":len(passed),"failed":sum(x["status"]=="FAILED" for x in results.values()),"uncertain":sum(x["status"]=="UNCERTAIN" for x in results.values()),"skipped_private_or_local":sum(x["status"]=="SKIPPED_PRIVATE_OR_LOCAL" for x in results.values()),"master_playlist_entries":len(passed),"master_playlist_file":OUT.name,"entries":items,"important":"Initial HTTP/HLS probe only; not actual playback, regional availability, startup speed, or redistribution permission. Existing source playlists and temporay.m3u are not modified."}
    REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\\n",encoding="utf-8")
    md=["# PlayON All-Servers Master Analysis","",f"- Generated UTC: {now}",f"- Configured sources: {len(sources)}",f"- Source entries: {len(entries)}",f"- Unique stream URLs: {len(items)}",f"- Passed initial HTTP/HLS probe: {len(passed)}",f"- Failed: {report['failed']}",f"- Uncertain: {report['uncertain']}",f"- Skipped private/local: {report['skipped_private_or_local']}","","## Per-server scan"]
    for s in source_report: md.append(f"- **{s['server']}** ({s['file']}): {s['status']}; entries: {s.get('entries',0)}")
    md += ["","## Limitations","- Probe success is not a guarantee of actual video playback, region access, or sub-3-second startup.","- Private/BDIX/local addresses are skipped, not labelled dead.","- Same-channel alternate URLs are preserved as repeated EXTINF entries; some players may show duplicates.","- This is a separate candidate playlist. No active source or temporay.m3u is changed.",""]
    MD.write_text("\\n".join(md),encoding="utf-8")
    print(f"Done: {len(sources)} sources; {len(entries)} entries; {len(items)} unique URLs; {len(passed)} passed initial probe.")
if __name__=="__main__": main()
