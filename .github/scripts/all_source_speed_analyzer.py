#!/usr/bin/env python3
"""Probe configured PlayON feeds and publish one validated tier-ordered playlist."""
import concurrent.futures, json, re, statistics, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "playon-sources.json"
TEMP = ROOT / "temporay.m3u"
REPORT = ROOT / "reports" / "all-source-speed-latest.json"
OUT = ROOT / "reports" / "all-source-speed-candidate.m3u"
TIMEOUT, REPEATS, WORKERS = 8, 3, 40
MAX_READ = 65536
STRONG_MS, MEDIUM_MS = 1500, 3500
HEADERS = {"User-Agent": "PlayON-All-Source-Speed-Analyzer/1.0", "Accept": "*/*", "Range": "bytes=0-65535"}
OWN_RAW = "https://raw.githubusercontent.com/Avijeet72/my-playlist/"

def fetch(url):
    req = urllib.request.Request(url, headers=HEADERS)
    start = time.perf_counter()
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        body = r.read(MAX_READ)
        elapsed = (time.perf_counter() - start) * 1000
        if not 200 <= r.status < 300 or not body:
            raise RuntimeError("http_%s_empty" % r.status)
        return body, elapsed

def parse_playlist(text, server):
    rows, current = [], None
    for raw in text.replace("\r", "").splitlines():
        line = raw.strip()
        if line.startswith("#EXTINF"):
            current = {"extinf": line, "server": server, "url": None}
        elif current and line.startswith("#PLAYON-SOURCE:"):
            payload = line.split(":", 1)[1]
            if "|" in payload:
                srv, url = payload.split("|", 1)
                if url.strip().startswith(("http://", "https://")):
                    rows.append({**current, "server": srv.strip() or server, "url": url.strip()})
        elif current and line.startswith(("http://", "https://")):
            rows.append({**current, "url": line})
            current = None
    return rows

def load_feed(item):
    name, filename, url = item.get("name", "Unnamed"), item.get("output_file", ""), item.get("source_url", "")
    # Prefer this run's validated active output for every configured/discovered
    # feed. Only fetch the upstream URL when no generated local output exists.
    local = ROOT / filename
    if filename and local.exists():
        body = local.read_bytes()
    elif url.startswith(OWN_RAW):
        body, _ = fetch(url)
    else:
        body, _ = fetch(url)
    rows = parse_playlist(body.decode("utf-8-sig", "replace"), name)
    return name, rows

def probe(url):
    try:
        body, elapsed = fetch(url)
        if body.lstrip().startswith(b"#EXTM3U"):
            lines = [x.strip() for x in body.decode("utf-8", "replace").splitlines()
                     if x.strip() and not x.lstrip().startswith("#")]
            if not lines:
                return False, elapsed, "empty_hls", False
            child_url = urllib.parse.urljoin(url, lines[0])
            child, child_ms = fetch(child_url)
            elapsed += child_ms
            if child.lstrip().startswith(b"#EXTM3U"):
                parts = [x.strip() for x in child.decode("utf-8", "replace").splitlines()
                         if x.strip() and not x.lstrip().startswith("#")]
                if parts:
                    _, seg_ms = fetch(urllib.parse.urljoin(child_url, parts[0]))
                    elapsed += seg_ms
        return True, elapsed, "passed", False
    except urllib.error.HTTPError as e:
        return False, None, "http_%s" % e.code, e.code in (404, 410)
    except Exception as e:
        reason = str(e).lower()
        dead = "http 404" in reason or "http 410" in reason or "http_404" in reason or "http_410" in reason
        return False, None, type(e).__name__, dead

def classify(samples, dead_count):
    successes = len(samples)
    median = round(statistics.median(samples), 1) if samples else None
    if successes == 0 and dead_count == REPEATS:
        tier = "DEAD"
    elif successes == 0:
        tier = "UNCERTAIN"
    elif successes == 1:
        tier = "SLOW"
    elif successes == 2:
        tier = "MEDIUM" if median <= MEDIUM_MS else "SLOW"
    elif median <= STRONG_MS:
        tier = "STRONG"
    elif median <= MEDIUM_MS:
        tier = "MEDIUM"
    else:
        tier = "SLOW"
    return tier, median

def test_source(source):
    samples, details, dead = [], [], 0
    for n in range(REPEATS):
        ok, ms, detail, is_dead = probe(source["url"])
        details.append(detail)
        if ok and ms is not None:
            samples.append(ms)
        dead += int(is_dead)
        if n + 1 < REPEATS:
            time.sleep(0.25)
    tier, median = classify(samples, dead)
    return {**source, "tier": tier, "successes": len(samples), "attempts": REPEATS,
            "median_ms": median, "details": details}

def norm(s):
    return re.sub(r"[^a-z0-9]+", "", (s or "").casefold())

def main():
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    feeds = list(cfg.get("playlists", []))
    discovered_path = ROOT / "discovered-playlist-feeds.json"
    if discovered_path.exists():
        discovered = json.loads(discovered_path.read_text(encoding="utf-8"))
        feeds.extend(discovered.get("playlists", []))
        print(f"Repository-discovered feeds loaded by analyzer: {len(discovered.get('playlists', []))}")
    feed_results, source_rows, errors = [], [], []
    # Scan every configured feed, regardless of its updater enabled flag.
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        futures = {pool.submit(load_feed, x): x for x in feeds}
        for f in concurrent.futures.as_completed(futures):
            item = futures[f]
            try:
                name, rows = f.result()
                feed_results.append({"server": name, "file": item.get("output_file"), "status": "LOADED", "entries": len(rows)})
                source_rows.extend(rows)
            except Exception as e:
                feed_results.append({"server": item.get("name"), "file": item.get("output_file"),
                                     "status": "LOAD_FAILED", "error": type(e).__name__})
                errors.append(item.get("name", "unknown"))
    if TEMP.exists():
        rows = parse_playlist(TEMP.read_text(encoding="utf-8-sig", errors="replace"), "Temporary current playlist")
        source_rows.extend(rows)
        feed_results.append({"server": "Temporary current playlist", "file": TEMP.name, "status": "LOADED", "entries": len(rows)})

    # Deduplicate per channel, not globally: one URL may legitimately serve
    # different channels. Preserve all server attributions for each channel URL.
    unique = {}
    for row in source_rows:
        url = row.get("url")
        if not url:
            continue
        extinf = row.get("extinf", "")
        tvg_id = re.search(r'\btvg-id="([^"]+)"', extinf, re.I)
        display = extinf.rsplit(",", 1)[-1].strip() if "," in extinf else row.get("server", "")
        channel_key = tvg_id.group(1).casefold() if tvg_id else norm(display)
        key = (channel_key, url)
        entry = unique.setdefault(key, {**row, "servers": []})
        if row["server"] not in entry["servers"]:
            entry["servers"].append(row["server"])
    sources = list(unique.values())
    if not sources:
        raise SystemExit("No source URLs found; no output files changed.")

    tested = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = [pool.submit(test_source, s) for s in sources]
        for f in concurrent.futures.as_completed(futures):
            tested.append(f.result())

    groups = {}
    for r in tested:
        extinf = r["extinf"]
        tvg_id = re.search(r'\btvg-id="([^"]+)"', extinf, re.I)
        name = extinf.rsplit(",", 1)[-1].strip() if "," in extinf else r["server"]
        key = tvg_id.group(1).casefold() if tvg_id else norm(name)
        if norm(name) in {"ekattorhd", "ekattortv"}:
            name = "Ekattor TV"
            extinf = extinf.rsplit(",", 1)[0] + "," + name if "," in extinf else extinf
        g = groups.setdefault(key, {"key": key, "extinf": extinf, "name": name, "sources": []})
        g["sources"].append(r)

    order = {"STRONG": 0, "MEDIUM": 1, "SLOW": 2, "UNCERTAIN": 3, "DEAD": 4}
    for g in groups.values():
        g["sources"].sort(key=lambda r: (
            order[r["tier"]],
            0 if any("aynaott" in x.casefold() for x in r.get("servers", [])) else
            1 if any("akash" in x.casefold() and "ott" in x.casefold() for x in r.get("servers", [])) else 2,
            r["median_ms"] if r["median_ms"] is not None else 10**12
        ))

    # Preserve the channel sequence from the temporary/master playlist.
    # New channels absent from that sequence are appended alphabetically.
    preferred_order = {}
    if TEMP.exists():
        for line in TEMP.read_text(encoding="utf-8-sig", errors="replace").splitlines():
            line = line.strip()
            if not line.startswith("#EXTINF"):
                continue
            tvg_id = re.search(r'\btvg-id="([^"]+)"', line, re.I)
            display = line.rsplit(",", 1)[-1].strip() if "," in line else ""
            channel_key = tvg_id.group(1).casefold() if tvg_id else norm(display)
            if channel_key and channel_key not in preferred_order:
                preferred_order[channel_key] = len(preferred_order)

    def render():
        # One EXTINF/logo record per channel; preserve master order and keep source failover STRONG > MEDIUM > SLOW.
        lines = ["#EXTM3U", "# One consolidated playlist; channel order follows temporay.m3u; source failover order: STRONG > MEDIUM > SLOW."]
        for g in sorted(groups.values(), key=lambda x: (preferred_order.get(x["key"], 10**12), x["name"].casefold())):
            chosen = [s for s in g["sources"] if s["tier"] in {"STRONG", "MEDIUM", "SLOW"}]
            if not chosen:
                continue
            lines.append(g["extinf"])
            for source in chosen:
                ms = str(source["median_ms"]) if source["median_ms"] is not None else "NA"
                server = source["servers"][0] if source["servers"] else source["server"]
                lines.append(f"#PLAYON-SOURCE-TIER:{source['tier']}|success={source['successes']}/3|median_ms={ms}")
                lines.append(f"#PLAYON-SOURCE:{server}|{source['url']}")
        return "\n".join(lines) + "\n"

    output_text = render()
    # Validate the final artifact before touching the existing playlist.
    blocks = re.split(r"(?m)(?=^#EXTINF)", output_text)
    extinf_count = sum(1 for line in output_text.splitlines() if line.startswith("#EXTINF"))
    if not output_text.startswith("#EXTM3U\n") or extinf_count == 0:
        raise SystemExit("Playlist validation failed: missing header or channel entries.")
    for block in blocks:
        if not block.startswith("#EXTINF"):
            continue
        tiers = [re.search(r"#PLAYON-SOURCE-TIER:([A-Z]+)", line).group(1)
                 for line in block.splitlines() if line.startswith("#PLAYON-SOURCE-TIER:")]
        if not tiers or any(t not in {"STRONG", "MEDIUM", "SLOW"} for t in tiers):
            raise SystemExit("Playlist validation failed: invalid/empty channel source block.")
        if tiers != sorted(tiers, key=lambda t: order[t]):
            raise SystemExit("Playlist validation failed: source tier order is incorrect.")
        if sum(1 for line in block.splitlines() if line.startswith("#EXTINF")) != 1:
            raise SystemExit("Playlist validation failed: duplicate EXTINF in channel block.")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(output_text, encoding="utf-8")

    counts = {t: sum(x["tier"] == t for x in tested) for t in ("STRONG", "MEDIUM", "SLOW", "UNCERTAIN", "DEAD")}
    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "configured_feed_count": len(feeds) + (1 if TEMP.exists() else 0),
        "feed_results": feed_results, "feed_load_failures": errors,
        "playlist_entries": len(source_rows), "unique_urls": len(sources),
        "tested_urls": len(tested), "tier_counts": counts,
        "thresholds_ms": {"STRONG_max_median": STRONG_MS, "MEDIUM_max_median": MEDIUM_MS,
                          "SLOW": "median above MEDIUM threshold or intermittent success"},
        "classification": {
            "STRONG": "3/3 successful HLS/media probes and median <= 1500 ms",
            "MEDIUM": "median <= 3500 ms with 2/3 or 3/3 successful probes",
            "SLOW": "at least one successful probe but median > 3500 ms, or intermittent slow response",
            "UNCERTAIN": "no successful probes, but not confirmed HTTP 404/410 on all three attempts",
            "DEAD": "HTTP 404/410 on all three attempts"
        },
        "channels": [{"name": g["name"], "sources": [
            {"server": s["server"], "also_found_on": s["servers"], "url": s["url"],
             "tier": s["tier"], "successes": s["successes"], "median_ms": s["median_ms"],
             "details": s["details"]} for s in g["sources"]]} for g in groups.values()],
        "safety": "Publishes one consolidated PlayON.m3u with one EXTINF per tvg-id (or normalized name), STRONG > MEDIUM > SLOW URLs, AynaOTT before Akash OTT within each tier when both are present. Uncertain and Dead are report-only; output is validated before replacing the previous file.",
        "limitations": ["Runner latency is not the viewer's device/ISP startup time.", "Successful manifest/segment probes do not guarantee full playback, authorization, or uninterrupted viewing."]
    }
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"feeds": len(feed_results), "entries": len(source_rows), "unique_urls": len(sources),
                      "tested": len(tested), "tier_counts": counts, "failed_feeds": errors}, indent=2))

if __name__ == "__main__":
    main()
