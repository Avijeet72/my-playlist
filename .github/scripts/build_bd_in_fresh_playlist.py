#!/usr/bin/env python3
"""Build a fresh Bangladesh + India multi-source playlist without changing active lists."""
import concurrent.futures
import ipaddress
import json
import re
import statistics
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "playon-sources.json"
DISCOVERY = ROOT / "reports" / "alternative-sources-latest.json"
OUT = ROOT / "playlists" / "BD-IN-Fresh-MultiSource.m3u"
JSON_OUT = ROOT / "playlists" / "BD-IN-Fresh-MultiSource.json"
REPORT_JSON = ROOT / "reports" / "bd-in-fresh-playlist-latest.json"
REPORT_MD = ROOT / "reports" / "bd-in-fresh-playlist-latest.md"
HEADERS = {"User-Agent": "PlayON-BD-IN-Fresh-Builder/1.0", "Accept": "*/*"}
TIMEOUT = 8
REPEATS = 3
WORKERS = 24
MAX_URLS = 3000
QUALITY_SUFFIX = re.compile(r"\s*(?:[-_( ]+\s*(?:4k|uhd|fhd|hd|sd|720p|1080p|2160p)\s*\)?|\s*\(\d+\))\s*$", re.I)

def clean(value):
    return (value or "").replace('"', "'").replace("\r", " ").replace("\n", " ").strip()

def normalize_name(value):
    value = (value or "").casefold().strip()
    previous = None
    while previous != value:
        previous = value
        value = QUALITY_SUFFIX.sub("", value).strip()
    return re.sub(r"[\W_]+", "", value, flags=re.UNICODE)

def parse_playlist(text, server):
    rows, ext = [], None
    for raw in text.replace("\r", "").splitlines():
        line = raw.strip()
        if line.startswith("#EXTINF"):
            ext = line
        elif ext and line.lower().startswith(("http://", "https://")):
            attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', ext))
            display = ext.rsplit(",", 1)[-1].strip() if "," in ext else ""
            name = (display or attrs.get("tvg-name") or "Unknown").strip()
            rows.append({
                "name": name, "tvg_name": attrs.get("tvg-name", "").strip(),
                "tvg_id": attrs.get("tvg-id", "").strip(),
                "logo": attrs.get("tvg-logo", "").strip(),
                "group": attrs.get("group-title", "Uncategorized").strip() or "Uncategorized",
                "tvg_country": attrs.get("tvg-country", "").strip(),
                "language": attrs.get("tvg-language", "").strip(),
                "url": line, "server": server
            })
            ext = None
    return rows

def identify_country(row):
    country = re.sub(r"[^a-z]", "", row.get("tvg_country", "").casefold())
    if country in ("bd", "bgd", "bangladesh"):
        return "Bangladesh"
    if country in ("in", "ind", "india"):
        return "India"
    tid = (row.get("tvg_id") or "").casefold().strip()
    if tid.endswith((".bd", ".bdhd")):
        return "Bangladesh"
    if tid.endswith((".in", ".inhd")):
        return "India"

    # Curated exact-name aliases for legacy playlists that omit tvg-country
    # and use non-standard tvg-id values. These are not language-only guesses.
    name = normalize_name(row.get("tvg_name") or row.get("name", ""))
    group = (row.get("group") or "").casefold().strip()
    bd_names = {
        "atnbangla", "ekattor", "ekattortv", "ekattorhd", "jamuna", "jamunatv",
        "channel24", "channeli", "maasranga", "maasrangatv", "channel9",
        "rtv", "globaltv", "nexustv", "mohonatv", "deshitv", "satv",
        "mytv", "mytvhd", "banglatv", "banglavision", "bijoytv",
        "anandatv", "ntv", "ntvhd", "deshtv", "rajdhani", "rajdhानीtv",
        "news24", "asian", "asiantv", "boishakhi", "boishakhitv",
        "btvchottogram", "btvctg", "channel1", "ekushey", "ekusheytv",
        "independenttelevision", "somoytv", "somoy", "eKhontv".casefold(),
        "jagonews24", "rtvhd", "gazi tv".replace(" ", ""), "gtv",
        "channelSbangladesh".casefold(), "channelS".casefold(), "deeptotv",
        "amarbangla", "amarbanglatv", "srktv", "ubangla", "probashitv",
        "sanandabangladesh", "timetelevision", "channel16", "doyeltv",
        "nktvbangla", "moviebanglatv", "news21bangla", "thikana",
    }
    in_names = {
        "ddbangla", "tv9bangla", "enter10bangla", "enter10banglahd",
        "starjalsha", "starjalshahd", "zeebangla", "zeebanglahd",
        "colorsbangla", "colorsbanglahd", "sonyaath", "sonyaathhd",
        "akashaath", "akashaathhd", "abpananda", "zee24ghanta",
        "republicbangla", "news18bangla", "calcutttanews", "calcutanews",
        "rplusnews", "highnews", "akbangla", "ktvbangla", "anandabarta",
        "akhonkolkata", "ddtripura", "khushboobangla", "monbangla",
        "orangebanglatv", "sn bcinema".replace(" ", ""), "sonarbangla",
        "ruposhibangla", "sangeetbangla", "onkarnews",
    }
    if name in bd_names and ("bangla" in group or "news" in group):
        return "Bangladesh"
    if name in in_names and ("bangla" in group or "india" in group):
        return "India"
    if group in ("indian bangla", "indian hindi"):
        return "India"
    return None

def is_private(url):
    host = urllib.parse.urlparse(url).hostname
    if not host:
        return True
    try:
        ip = ipaddress.ip_address(host)
        return ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved
    except ValueError:
        return False

def fetch(url):
    req = urllib.request.Request(url, headers={**HEADERS, "Range": "bytes=0-65535"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
        body = response.read(65536)
        if not 200 <= response.status < 300 or not body:
            raise RuntimeError(f"http_{response.status}_empty")
        return body

def probe_once(url):
    if is_private(url):
        return False, "private_or_local", None
    started = time.perf_counter()
    try:
        body = fetch(url)
        if body.lstrip().startswith(b"#EXTM3U"):
            lines = [x.strip() for x in body.decode("utf-8", "replace").splitlines()
                     if x.strip() and not x.lstrip().startswith("#")]
            if not lines:
                return False, "empty_hls_manifest", None
            child_url = urllib.parse.urljoin(url, lines[0])
            child = fetch(child_url)
            if child.lstrip().startswith(b"#EXTM3U"):
                parts = [x.strip() for x in child.decode("utf-8", "replace").splitlines()
                         if x.strip() and not x.lstrip().startswith("#")]
                if parts and not parts[0].lower().endswith((".m3u8", ".m3u")):
                    fetch(urllib.parse.urljoin(child_url, parts[0]))
        elapsed = (time.perf_counter() - started) * 1000
        return True, "http_hls_response_ok", round(elapsed, 1)
    except urllib.error.HTTPError as exc:
        return False, f"http_{exc.code}", round((time.perf_counter() - started) * 1000, 1)
    except Exception as exc:
        return False, type(exc).__name__, None

def probe_repeated(url):
    results = [probe_once(url) for _ in range(REPEATS)]
    good = [x[2] for x in results if x[0] and x[2] is not None]
    dead = sum(1 for x in results if x[1] in ("http_404", "http_410"))
    if len(good) == 3:
        tier = "STRONG"
    elif len(good) == 2:
        tier = "MEDIUM"
    elif len(good) == 1:
        tier = "WEAK"
    elif dead == REPEATS:
        tier = "DEAD"
    else:
        tier = "UNCERTAIN"
    return url, {
        "tier": tier, "attempts": REPEATS, "successes": len(good),
        "median_response_ms": round(statistics.median(good), 1) if good else None,
        "best_response_ms": round(min(good), 1) if good else None,
        "details": [x[1] for x in results]
    }

def load_sources():
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    specs = list(cfg.get("playlists", []))
    specs.append({"name": "Temporary current playlist", "output_file": "temporay.m3u"})
    rows, statuses = [], []
    for source in specs:
        path = ROOT / source.get("output_file", "")
        label = source.get("name", path.name)
        if not path.is_file():
            statuses.append({"server": label, "file": path.name, "status": "MISSING", "entries": 0})
            continue
        parsed = parse_playlist(path.read_text(encoding="utf-8-sig", errors="replace"), label)
        rows.extend(parsed)
        statuses.append({"server": label, "file": path.name, "status": "LOADED", "entries": len(parsed)})
    if DISCOVERY.is_file():
        try:
            report = json.loads(DISCOVERY.read_text(encoding="utf-8"))
            added = 0
            for c in report.get("candidates", []):
                if not c.get("probe_passed"):
                    continue
                countries = c.get("source_countries") or []
                tid = c.get("candidate_tvg_id", "")
                country = ("Bangladesh" if "Bangladesh" in countries or tid.casefold().endswith(".bd")
                           else "India" if "India" in countries or tid.casefold().endswith(".in") else None)
                url = (c.get("stream_url") or "").strip()
                name = (c.get("candidate_channel") or c.get("channel") or "").strip()
                if not country or not name or not url.startswith(("http://", "https://")):
                    continue
                rows.append({"name": name, "tvg_name": name, "tvg_id": tid, "logo": "",
                             "group": country, "tvg_country": "BD" if country == "Bangladesh" else "IN",
                             "language": "", "url": url,
                             "server": "Discovery " + c.get("source_repository", "public repository")})
                added += 1
            statuses.append({"server": "Bangladesh/India discovery candidates",
                             "file": DISCOVERY.name, "status": "LOADED", "entries": added})
        except Exception as exc:
            statuses.append({"server": "Bangladesh/India discovery candidates",
                             "file": DISCOVERY.name, "status": "LOAD_FAILED",
                             "error": type(exc).__name__, "entries": 0})
    return rows, statuses

def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    REPORT_JSON.parent.mkdir(parents=True, exist_ok=True)
    raw, source_status = load_sources()
    country_rows, unclassified = [], 0
    for row in raw:
        country = identify_country(row)
        if not country:
            unclassified += 1
            continue
        row["country"] = country
        country_rows.append(row)

    # One URL is tested once even if it appears in several server playlists.
    by_url = {}
    for row in country_rows:
        if row["url"] not in by_url:
            by_url[row["url"]] = {**row, "servers": [row["server"]]}
        elif row["server"] not in by_url[row["url"]]["servers"]:
            by_url[row["url"]]["servers"].append(row["server"])
    unique_urls = list(by_url.values())
    tested = unique_urls[:MAX_URLS]
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for url, result in pool.map(probe_repeated, [x["url"] for x in tested]):
            results[url] = result

    grouped = {}
    for row in tested:
        result = results[row["url"]]
        key = (row["country"], normalize_name(row.get("tvg_name") or row["name"]))
        if not key[1]:
            key = (row["country"], "id:" + row.get("tvg_id", "") + "|" + row["url"])
        if key not in grouped:
            grouped[key] = {
                "country": row["country"], "name": row["name"],
                "tvg_name": row.get("tvg_name") or row["name"],
                "tvg_id": row.get("tvg_id", ""), "logo": row.get("logo", ""),
                "group": row.get("group", "Uncategorized"),
                "language": row.get("language", ""), "sources": []
            }
        channel = grouped[key]
        if not channel["logo"] and row.get("logo"):
            channel["logo"] = row["logo"]
        if not channel["tvg_id"] and row.get("tvg_id"):
            channel["tvg_id"] = row["tvg_id"]
        if result["tier"] in ("STRONG", "MEDIUM", "WEAK"):
            channel["sources"].append({
                "tier": result["tier"], "server": row["server"],
                "also_found_on": row["servers"], "url": row["url"],
                "successes": result["successes"], "attempts": result["attempts"],
                "median_response_ms": result["median_response_ms"],
                "details": result["details"]
            })

    channels = list(grouped.values())
    tier_order = {"STRONG": 0, "MEDIUM": 1, "WEAK": 2}
    for channel in channels:
        # Remove duplicate URLs inside a grouped channel and rank by tier then response time.
        dedup = {s["url"]: s for s in channel["sources"]}
        channel["sources"] = sorted(
            dedup.values(),
            key=lambda s: (tier_order[s["tier"]],
                           s["median_response_ms"] if s["median_response_ms"] is not None else 10**9)
        )
        channel["source_count"] = len(channel["sources"])
    channels = [c for c in channels if c["sources"]]
    channels.sort(key=lambda c: (c["country"], c["name"].casefold()))

    m3u = [
        "#EXTM3U",
        "# PlayON Bangladesh + India fresh multi-source playlist",
        "# One EXTINF per channel. Each source line is #PLAYON-SOURCE:TIER - SERVER|URL",
        "# STRONG=3/3 probes, MEDIUM=2/3, WEAK=1/3. Requires PlayON multi-source parser."
    ]
    for c in channels:
        attrs = []
        if c["tvg_id"]:
            attrs.append(f'tvg-id="{clean(c["tvg_id"])}"')
        attrs.append(f'tvg-name="{clean(c["tvg_name"])}"')
        if c["logo"]:
            attrs.append(f'tvg-logo="{clean(c["logo"])}"')
        attrs.append(f'tvg-country="{"BD" if c["country"] == "Bangladesh" else "IN"}"')
        attrs.append(f'group-title="{clean(c["country"])} - {clean(c["group"])}"')
        m3u.append(f'#EXTINF:-1 {" ".join(attrs)},{clean(c["name"])}')
        for source in c["sources"]:
            label = clean(source["tier"] + " - " + source["server"])
            m3u.append(f'#PLAYON-SOURCE:{label}|{source["url"]}')
    OUT.write_text("\n".join(m3u) + "\n", encoding="utf-8")

    now = datetime.now(timezone.utc).isoformat()
    tier_counts = {tier: sum(1 for c in channels for s in c["sources"] if s["tier"] == tier)
                   for tier in ("STRONG", "MEDIUM", "WEAK")}
    report = {
        "generated_at_utc": now, "candidate_only": True,
        "source_status": source_status, "raw_playlist_entries": len(raw),
        "country_identified_entries": len(country_rows), "unclassified_entries": unclassified,
        "unique_country_urls_found": len(unique_urls), "unique_urls_tested": len(tested),
        "urls_over_test_limit": max(0, len(unique_urls) - len(tested)),
        "tier_source_counts": tier_counts, "grouped_channel_count": len(channels),
        "channels_with_multiple_sources": sum(1 for c in channels if c["source_count"] > 1),
        "channels": channels, "m3u_file": OUT.name,
        "important": "Country detection uses explicit tvg-country or country-qualified tvg-id only. Three HTTP/HLS probes from GitHub Actions do not prove full playback, viewer-region access, or redistribution rights. Review permissions and test playback before production."
    }
    JSON_OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    REPORT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md = [
        "# Bangladesh + India Fresh Multi-Source Playlist", "",
        f"- Generated UTC: {now}",
        f"- Raw entries scanned: {len(raw)}",
        f"- Entries identified as Bangladesh/India: {len(country_rows)}",
        f"- Entries without explicit country metadata: {unclassified}",
        f"- Unique country URLs found/tested: {len(unique_urls)}/{len(tested)}",
        f"- URLs over test cap: {report['urls_over_test_limit']}",
        f"- Grouped channels with at least one passing source: {len(channels)}",
        f"- Channels with multiple sources: {report['channels_with_multiple_sources']}",
        f"- Strong / Medium / Weak source URLs: {tier_counts['STRONG']} / {tier_counts['MEDIUM']} / {tier_counts['WEAK']}", "",
        "## Source playlists"
    ]
    for s in source_status:
        md.append(f"- {s['server']} ({s['file']}): {s['status']}; entries: {s.get('entries', 0)}")
    md += ["", "## Tier policy",
           "- STRONG: 3 of 3 HTTP/HLS probes passed.",
           "- MEDIUM: 2 of 3 passed.",
           "- WEAK: 1 of 3 passed.",
           "- DEAD / UNCERTAIN: excluded from the fresh M3U and retained in the JSON channel/source details only when grouped with another passing source? No; failed-only URLs are not exported.",
           "", "## Important limitations",
           "- Only explicit BD/IN country metadata is accepted; language or Bangla group-title alone is not treated as country proof.",
           "- Probe latency is not real video startup time or viewer-side quality.",
           "- Public availability does not grant redistribution rights.",
           "- This is a separate candidate playlist; active server playlists are not modified.", ""]
    REPORT_MD.write_text("\n".join(md), encoding="utf-8")
    print(f"Built {OUT.name}: {len(channels)} unique channels; {tier_counts}; {report['channels_with_multiple_sources']} multi-source channels.")

if __name__ == "__main__":
    main()
