#!/usr/bin/env python3
"""Measure public IPTV source responsiveness and build report-only ranked candidates."""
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
RAW = "https://raw.githubusercontent.com/Avijeet72/my-playlist/main/"
CONFIG = ROOT / "playon-sources.json"
EXTRA = [{"name": "Temporary current playlist", "output_file": "temporay.m3u"}]
OUT = ROOT / "smart-speed-ranked-candidates.m3u"

# A production-style backup playlist containing only URLs that passed all repeated probes.
BACKUP_OUT = ROOT / "backupserver4.m3u"
BACKUP_JSON_OUT = ROOT / "reports" / "backupserver4-report.json"
BACKUP_MD_OUT = ROOT / "reports" / "backupserver4-report.md"
JSON_OUT = ROOT / "reports" / "smart-channel-speed-latest.json"
MD_OUT = ROOT / "reports" / "smart-channel-speed-latest.md"
HEADERS = {"User-Agent": "PlayON-Smart-Speed-Checker/1.0", "Accept": "*/*"}
TIMEOUT = 7
REPEATS = 3
MAX_URLS = 2500
WORKERS = 20
MAX_READ = 65536

def fetch(url, headers=None):
    req = urllib.request.Request(url, headers={**HEADERS, **(headers or {})})
    start = time.perf_counter()
    with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
        data = response.read(MAX_READ)
        elapsed = (time.perf_counter() - start) * 1000
        return response.status, data, elapsed

def parse_playlist(body, server):
    rows, ext = [], None
    for raw in body.decode("utf-8-sig", "replace").replace("\r", "").splitlines():
        line = raw.strip()
        if line.startswith("#EXTINF"):
            ext = line
        elif ext and line.lower().startswith(("http://", "https://")):
            attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', ext))
            name = (ext.rsplit(",", 1)[-1] if "," in ext else attrs.get("tvg-name", "Unknown")).strip()
            rows.append({"name": name or "Unknown", "tvg_name": attrs.get("tvg-name", "").strip(),
                         "tvg_id": attrs.get("tvg-id", "").strip(), "logo": attrs.get("tvg-logo", "").strip(),
                         "group": attrs.get("group-title", "Uncategorized").strip() or "Uncategorized",
                         "url": line, "server": server})
            ext = None
    return rows

def is_private(url):
    host = urllib.parse.urlparse(url).hostname
    if not host:
        return True
    try:
        ip = ipaddress.ip_address(host)
        return ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved
    except ValueError:
        return False

def one_probe(url):
    if is_private(url):
        return {"ok": False, "status": "SKIPPED_PRIVATE_OR_LOCAL", "latency_ms": None, "detail": "private/local address"}
    try:
        status, data, elapsed = fetch(url, {"Range": "bytes=0-65535"})
        if not 200 <= status < 300 or not data:
            return {"ok": False, "status": "FAILED", "latency_ms": round(elapsed, 1), "detail": f"http_{status}_empty"}
        content = data.lstrip()
        if content.startswith(b"#EXTM3U"):
            lines = [x.strip() for x in content.decode("utf-8", "replace").splitlines()
                     if x.strip() and not x.lstrip().startswith("#")]
            if not lines:
                return {"ok": False, "status": "FAILED", "latency_ms": round(elapsed, 1), "detail": "empty_hls_manifest"}
            child = urllib.parse.urljoin(url, lines[0])
            cs, cb, child_ms = fetch(child, {"Range": "bytes=0-65535"})
            if not 200 <= cs < 300 or not cb:
                return {"ok": False, "status": "FAILED", "latency_ms": round(elapsed + child_ms, 1), "detail": f"hls_child_http_{cs}"}
            # A media playlist's first segment is a useful extra check; master playlists may point to another playlist.
            if cb.lstrip().startswith(b"#EXTM3U"):
                segs = [x.strip() for x in cb.decode("utf-8", "replace").splitlines()
                        if x.strip() and not x.lstrip().startswith("#")]
                if segs and not segs[0].lower().endswith((".m3u8", ".m3u")):
                    ss, sb, seg_ms = fetch(urllib.parse.urljoin(child, segs[0]), {"Range": "bytes=0-65535"})
                    if not 200 <= ss < 300 or not sb:
                        return {"ok": False, "status": "FAILED", "latency_ms": round(elapsed + child_ms + seg_ms, 1), "detail": f"hls_segment_http_{ss}"}
                    elapsed += child_ms + seg_ms
                else:
                    elapsed += child_ms
            else:
                elapsed += child_ms
        return {"ok": True, "status": "PASSED", "latency_ms": round(elapsed, 1), "detail": f"http_{status}_nonempty"}
    except urllib.error.HTTPError as e:
        return {"ok": False, "status": "FAILED", "latency_ms": None, "detail": f"http_{e.code}"}
    except Exception as e:
        return {"ok": False, "status": "UNCERTAIN", "latency_ms": None, "detail": type(e).__name__}

def probe_repeated(url):
    samples, details = [], []
    for _ in range(REPEATS):
        result = one_probe(url)
        details.append(result["detail"])
        if result["ok"] and result["latency_ms"] is not None:
            samples.append(result["latency_ms"])
    success = len(samples)
    confirmed_dead_attempts = sum(
        bool(re.search(r"(?:^|_)http_(?:404|410)$", detail))
        for detail in details
    )
    classification = (
        "STRONG" if success == REPEATS else
        "MEDIUM" if success == 2 else
        "WEAK" if success == 1 else
        "DEAD" if confirmed_dead_attempts == REPEATS else
        "UNCERTAIN"
    )
    return url, {"attempts": REPEATS, "successes": success, "success_rate_pct": round(success / REPEATS * 100, 1),
                 "median_response_ms": round(statistics.median(samples), 1) if samples else None,
                 "best_response_ms": round(min(samples), 1) if samples else None,
                 "status": "PASSED" if success == REPEATS else "PARTIAL" if success else "FAILED",
                 "classification": classification,
                 "confirmed_dead_attempts": confirmed_dead_attempts,
                 "details": details}

def norm(value):
    return re.sub(r"[\W_]+", "", (value or "").casefold(), flags=re.UNICODE)

def channel_key(row):
    name = norm(row.get("tvg_name") or row.get("name"))
    return "name:" + name if name else "id:" + row.get("tvg_id", "")

def clean(value):
    return (value or "").replace('"', "'").replace("\r", " ").replace("\n", " ").strip()

def main():
    (ROOT / "reports").mkdir(exist_ok=True)
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    sources = list(config.get("playlists", [])) + EXTRA
    entries, source_status = [], []
    for src in sources:
        filename, server = src.get("output_file", ""), src.get("name", "Unnamed")
        # Scan the configured original source URL, not only the previously filtered
        # active output. This lets the report detect dead and uncertain source links.
        url = src.get("source_url") or (RAW + urllib.parse.quote(filename, safe="/"))
        try:
            _, body, _ = fetch(url)
            rows = parse_playlist(body, server)
            entries.extend(rows)
            source_status.append({"server": server, "file": filename, "source_url": url,
                                  "status": "LOADED", "entries": len(rows)})
        except Exception as exc:
            source_status.append({"server": server, "file": filename, "source_url": url,
                                  "status": "LOAD_FAILED", "error": type(exc).__name__})

    unique = {}
    for row in entries:
        unique.setdefault(row["url"], row)
        if row["server"] not in unique[row["url"]].setdefault("servers", []):
            unique[row["url"]]["servers"].append(row["server"])
    candidates = list(unique.values())[:MAX_URLS]
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for url, result in pool.map(probe_repeated, [x["url"] for x in candidates]):
            results[url] = result

    groups = {}
    for row in candidates:
        key = channel_key(row)
        if key not in groups:
            groups[key] = {"name": row["name"], "tvg_name": row["tvg_name"] or row["name"],
                           "tvg_id": row["tvg_id"], "logo": row["logo"], "group": row["group"], "sources": []}
        if results[row["url"]]["successes"] > 0:
            groups[key]["sources"].append({"url": row["url"], "server": row["server"],
                "also_found_on": row["servers"], **results[row["url"]]})

    channels = []
    for group in groups.values():
        group["sources"].sort(key=lambda s: (-s["success_rate_pct"], s["median_response_ms"] if s["median_response_ms"] is not None else 10**9))
        group["source_count"] = len(group["sources"])
        for i, source in enumerate(group["sources"], 1):
            source["rank"] = i
        channels.append(group)
    channels.sort(key=lambda c: (not bool(c["sources"]), c["name"].casefold()))
    ranked = ["#EXTM3U", "# PlayON Smart Channel Speed Checker - report-only ranked candidates",
              "# Sources ranked by repeated HTTP/HLS probe success rate, then median response time.",
              "# Probe latency is not guaranteed player startup time; manual playback and permission review required."]
    for channel in channels:
        if not channel["sources"]:
            continue
        attrs = []
        if channel["tvg_id"]: attrs.append(f'tvg-id="{clean(channel["tvg_id"])}"')
        attrs.append(f'tvg-name="{clean(channel["tvg_name"])}"')
        if channel["logo"]: attrs.append(f'tvg-logo="{clean(channel["logo"])}"')
        attrs.append(f'group-title="{clean(channel["group"])}"')
        ranked.append(f'#EXTINF:-1 {" ".join(attrs)},{clean(channel["name"])}')
        for source in channel["sources"]:
            ranked.append(f'#PLAYON-SOURCE:{clean(source["server"])} | {source["url"]}')

    now = datetime.now(timezone.utc).isoformat()
    tested = list(results.values())
    passed = sum(x["successes"] == REPEATS for x in tested)
    partial = sum(0 < x["successes"] < REPEATS for x in tested)
    failed = sum(x["successes"] == 0 for x in tested)
    confirmed_dead = sum(x["classification"] == "DEAD" for x in tested)
    unverified = sum(x["classification"] in ("WEAK", "UNCERTAIN") for x in tested)
    dead_samples = [
        {"url": row["url"], "channel": row["name"], "server": row["server"],
         "details": results[row["url"]]["details"]}
        for row in candidates if results[row["url"]]["classification"] == "DEAD"
    ][:100]
    unverified_samples = [
        {"url": row["url"], "channel": row["name"], "server": row["server"],
         "classification": results[row["url"]]["classification"],
         "successes": results[row["url"]]["successes"],
         "details": results[row["url"]]["details"]}
        for row in candidates if results[row["url"]]["classification"] in ("WEAK", "UNCERTAIN")
    ][:100]
    report = {"generated_at_utc": now, "candidate_only": True, "repeats_per_url": REPEATS,
              "timeout_seconds_per_request": TIMEOUT, "source_status": source_status,
              "playlist_entries": len(entries), "unique_urls_found": len(unique),
              "unique_urls_tested": len(candidates), "urls_over_test_limit": max(0, len(unique)-len(candidates)),
              "fully_passed": passed, "partially_passed": partial, "failed": failed,
              "confirmed_dead_404_410_all_three_attempts": confirmed_dead,
              "unverified_weak_or_uncertain": unverified,
              "dead_samples": dead_samples, "unverified_samples": unverified_samples,
              "classification_policy": {
                  "STRONG": "3/3 successful HTTP/HLS probes",
                  "MEDIUM": "2/3 successful probes",
                  "WEAK": "1/3 successful probes",
                  "DEAD": "HTTP 404 or 410 on all 3 attempts",
                  "UNCERTAIN": "0/3 successful but not confirmed HTTP 404/410 on all attempts"
              },
              "channels_found": len(groups), "channels_with_testable_sources": sum(bool(c["sources"]) for c in channels),
              "channels_with_multiple_sources": sum(len(c["sources"]) > 1 for c in channels),
              "ranked_candidate_file": OUT.name, "channels": channels,
              "limitations": ["Measures GitHub Actions runner network, not the user's ISP or playback device.",
              "HTTP/HLS response and segment checks do not prove successful video playback or sub-3-second startup.",
              "Some TS streams may return a slow or large first response; results are indicative only.",
              "Private/local IP sources are skipped. No active playlist is changed."]}
    OUT.write_text("\n".join(ranked) + "\n", encoding="utf-8")

    # Build Backup Server 4 from fully passed URLs only (all 3/3 attempts).
    backup_lines = [
        "#EXTM3U",
        "# PlayON Backup Server 4 - only sources passing every repeated HTTP/HLS probe",
        "# One EXTINF per normalized channel name; multiple URLs are kept as PLAYON-SOURCE entries.",
        "# Probe success is not a guarantee of actual playback, region access, or reuse permission."
    ]
    backup_channels = []
    backup_url_count = 0
    for channel in channels:
        passed_sources = [s for s in channel["sources"] if s["successes"] == REPEATS]
        if not passed_sources:
            continue
        passed_sources.sort(key=lambda s: (
            -(s["success_rate_pct"]),
            s["median_response_ms"] if s["median_response_ms"] is not None else 10**9
        ))
        attrs = []
        if channel["tvg_id"]:
            attrs.append(f'tvg-id="{clean(channel["tvg_id"])}"')
        attrs.append(f'tvg-name="{clean(channel["tvg_name"])}"')
        if channel["logo"]:
            attrs.append(f'tvg-logo="{clean(channel["logo"])}"')
        attrs.append(f'group-title="{clean(channel["group"])}"')
        backup_lines.append(f'#EXTINF:-1 {" ".join(attrs)},{clean(channel["name"])}')
        for source in passed_sources:
            # No spaces around the pipe: PlayON's source parser expects Server|URL.
            backup_lines.append(f'#PLAYON-SOURCE:{clean(source["server"])}|{source["url"]}')
            backup_url_count += 1
        backup_channels.append({
            "name": channel["name"],
            "tvg_name": channel["tvg_name"],
            "tvg_id": channel["tvg_id"],
            "group": channel["group"],
            "passed_source_count": len(passed_sources),
            "sources": passed_sources
        })

    BACKUP_OUT.write_text("\n".join(backup_lines) + "\n", encoding="utf-8")
    multi_backup = sum(1 for c in backup_channels if c["passed_source_count"] > 1)
    backup_report = {
        "generated_at_utc": now,
        "playlist": BACKUP_OUT.name,
        "qualification": f"Every included URL passed {REPEATS}/{REPEATS} repeated HTTP/HLS probes.",
        "channel_count": len(backup_channels),
        "passed_url_count": backup_url_count,
        "channels_with_multiple_passed_sources": multi_backup,
        "channels": backup_channels,
        "limitations": [
            "Tests run from GitHub Actions runner network, not the user's ISP or device.",
            "HTTP/HLS probe success does not guarantee uninterrupted video playback or sub-3-second startup.",
            "Playback, region restrictions, and redistribution permission must be verified separately."
        ]
    }
    BACKUP_JSON_OUT.write_text(json.dumps(backup_report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    backup_md = [
        "# PlayON Backup Server 4 Report", "",
        f"- Generated UTC: {now}",
        f"- Qualification: every included URL passed {REPEATS}/{REPEATS} attempts",
        f"- Channels: {len(backup_channels)}",
        f"- Passed stream URLs: {backup_url_count}",
        f"- Channels with multiple passed URLs: {multi_backup}",
        "",
        "## Playlist",
        f"- `{BACKUP_OUT.name}`: one channel entry per normalized channel name, with all fully passed URLs grouped as ordered PlayON source entries.",
        "",
        "## Limitations"
    ] + [f"- {item}" for item in backup_report["limitations"]] + [""]
    BACKUP_MD_OUT.write_text("\n".join(backup_md), encoding="utf-8")
    JSON_OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md = ["# PlayON Smart Channel Speed Checker", "", f"- Generated UTC: {now}",
          f"- Configured playlists: {len(sources)}", f"- Playlist entries: {len(entries)}",
          f"- Unique URLs found: {len(unique)}", f"- URLs tested: {len(candidates)}",
          f"- Fully passed ({REPEATS}/{REPEATS}): {passed}", f"- Partially passed: {partial}",
          f"- Failed: {failed}", f"- Channels found: {len(groups)}",
          f"- Channels with multiple testable sources: {report['channels_with_multiple_sources']}", "",
          "## Source loading"]
    md += [f"- **{s['server']}** ({s['file']}): {s['status']}; entries {s.get('entries', 0)}" for s in source_status]
    md += ["", "## Fastest measured sources (first 30)"]
    ranked_rows = [(c["name"], s) for c in channels for s in c["sources"]]
    ranked_rows.sort(key=lambda x: (-x[1]["success_rate_pct"], x[1]["median_response_ms"] or 10**9))
    for name, source in ranked_rows[:30]:
        md.append(f"- **{name}** — {source['server']}: {source['success_rate_pct']}% success; median {source['median_response_ms']} ms; rank {source['rank']} for this channel.")
    md += ["", "## Limitations"] + [f"- {x}" for x in report["limitations"]] + [
        "", "Only candidate outputs and reports are written. Active playlists, including temporay.m3u, are never modified.", ""]
    MD_OUT.write_text("\n".join(md), encoding="utf-8")
    print(f"Completed: {len(candidates)} raw-source URLs tested; Strong {sum(x['classification']=='STRONG' for x in tested)}; "
          f"Medium {sum(x['classification']=='MEDIUM' for x in tested)}; Weak {sum(x['classification']=='WEAK' for x in tested)}; "
          f"Dead confirmed {confirmed_dead}; Uncertain {sum(x['classification']=='UNCERTAIN' for x in tested)}; channels {len(groups)}.")

if __name__ == "__main__":
    main()
