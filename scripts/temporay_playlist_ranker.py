#!/usr/bin/env python3
"""Group duplicate channel entries, probe every source repeatedly, and rank URLs."""
from collections import OrderedDict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import json
import re
import shutil
import statistics
import time

ROOT = Path(__file__).resolve().parents[1]
PLAYLIST = ROOT / "temporay.m3u"
BACKUPS = ROOT / "backups"
REPORTS = ROOT / "reports"
JSON_REPORT = REPORTS / "temporay-latest.json"
MD_REPORT = REPORTS / "temporay-latest.md"
REPEATS = 3
WORKERS = 16
TIMEOUT = 7
MAX_URLS = 2500
MAX_BYTES = 65536
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; PlayON-MultiSource-Ranker/1.0)",
    "Accept": "*/*",
    "Range": "bytes=0-65535",
}

def clean_attr(value):
    return (value or "").replace('"', "'").replace("\r", " ").replace("\n", " ").strip()

def attrs_from_extinf(line):
    return dict(re.findall(r'([\w-]+)="([^"]*)"', line))

def channel_key(entry):
    attrs = entry["attrs"]
    identity = attrs.get("tvg-id", "").strip() or attrs.get("tvg-name", "").strip() or entry["display"]
    return re.sub(r"[\W_]+", "", identity.casefold(), flags=re.UNICODE)

def parse_playlist(text):
    # Recover pasted blocks where line breaks were accidentally stored as literal \n.
    if r"\n#EXTINF" in text or r"\nhttps://" in text or r"\nhttp://" in text:
        text = text.replace(r"\r\n", "\n").replace(r"\n", "\n").replace(r"\r", "\n")
    entries = []
    current_ext = None
    directives = []
    for raw in text.replace("\r", "").splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("#EXTINF"):
            current_ext = line
            directives = []
        elif current_ext and line.startswith("#"):
            directives.append(line)
        elif current_ext and line.lower().startswith(("http://", "https://")):
            attrs = attrs_from_extinf(current_ext)
            display = current_ext.rsplit(",", 1)[-1].strip() if "," in current_ext else attrs.get("tvg-name", "Unknown")
            entries.append({
                "extinf": current_ext,
                "attrs": attrs,
                "display": display or attrs.get("tvg-name", "Unknown"),
                "directives": list(directives),
                "url": line,
            })
            current_ext = None
            directives = []
    return entries

def request_bytes(url):
    req = Request(url, headers=HEADERS)
    started = time.perf_counter()
    with urlopen(req, timeout=TIMEOUT) as response:
        data = response.read(MAX_BYTES)
        elapsed = (time.perf_counter() - started) * 1000
        return response.status, data, elapsed

def probe_once(url):
    try:
        status, data, elapsed = request_bytes(url)
        if not 200 <= status < 300 or not data:
            return "uncertain", None, f"http_{status}_empty"
        payload = data.lstrip()
        if payload.startswith(b"#EXTM3U"):
            lines = [x.strip() for x in payload.decode("utf-8", "replace").splitlines()
                     if x.strip() and not x.lstrip().startswith("#")]
            if not lines:
                return "uncertain", None, "empty_hls_manifest"
            child_url = urljoin(url, lines[0])
            child_status, child_data, child_ms = request_bytes(child_url)
            elapsed += child_ms
            if not 200 <= child_status < 300 or not child_data:
                return "uncertain", None, f"hls_child_http_{child_status}"
            child_payload = child_data.lstrip()
            if child_payload.startswith(b"#EXTM3U"):
                segments = [x.strip() for x in child_payload.decode("utf-8", "replace").splitlines()
                            if x.strip() and not x.lstrip().startswith("#")]
                if segments and not segments[0].lower().endswith((".m3u8", ".m3u")):
                    seg_status, seg_data, seg_ms = request_bytes(urljoin(child_url, segments[0]))
                    elapsed += seg_ms
                    if not 200 <= seg_status < 300 or not seg_data:
                        return "uncertain", None, f"hls_segment_http_{seg_status}"
        return "pass", round(elapsed, 1), f"http_{status}_data_ok"
    except HTTPError as exc:
        if exc.code in (404, 410):
            return "dead", None, f"http_{exc.code}"
        return "uncertain", None, f"http_{exc.code}"
    except (URLError, TimeoutError, OSError) as exc:
        return "uncertain", None, type(exc).__name__
    except Exception as exc:
        return "uncertain", None, type(exc).__name__

def probe_repeated(url):
    attempts = [probe_once(url) for _ in range(REPEATS)]
    passed = [lat for state, lat, _ in attempts if state == "pass" and lat is not None]
    dead_count = sum(state == "dead" for state, _, _ in attempts)
    if len(passed) == REPEATS:
        tier = "STRONG"
    elif len(passed) == 2:
        tier = "MEDIUM"
    elif len(passed) == 1:
        tier = "WEAK"
    elif dead_count == REPEATS:
        tier = "DEAD"
    else:
        tier = "UNCERTAIN"
    return {
        "url": url,
        "attempts": REPEATS,
        "successes": len(passed),
        "success_rate_pct": round(len(passed) * 100 / REPEATS, 1),
        "median_response_ms": round(statistics.median(passed), 1) if passed else None,
        "tier": tier,
        "details": [detail for _, _, detail in attempts],
    }

def main():
    if not PLAYLIST.is_file():
        raise SystemExit("temporay.m3u was not found")
    original = PLAYLIST.read_text(encoding="utf-8-sig", errors="replace")
    entries = parse_playlist(original)
    if not entries:
        raise SystemExit("No valid EXTINF + HTTP(S) URL entries found; playlist left unchanged.")

    channels = OrderedDict()
    for entry in entries:
        key = channel_key(entry)
        if key not in channels:
            channels[key] = {
                "display": entry["display"],
                "extinf": entry["extinf"],
                "attrs": entry["attrs"],
                "sources": OrderedDict(),
            }
        channel = channels[key]
        if entry["url"] not in channel["sources"]:
            channel["sources"][entry["url"]] = {"url": entry["url"], "directives": entry["directives"]}

    all_urls = list(OrderedDict((url, None) for c in channels.values() for url in c["sources"]).keys())
    to_test = all_urls[:MAX_URLS]
    results = {}
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(probe_repeated, url): url for url in to_test}
        for future in as_completed(futures):
            url = futures[future]
            try:
                results[url] = future.result()
            except Exception as exc:
                results[url] = {
                    "url": url, "attempts": REPEATS, "successes": 0,
                    "success_rate_pct": 0, "median_response_ms": None,
                    "tier": "UNCERTAIN", "details": [type(exc).__name__],
                }

    output = ["#EXTM3U", "# PlayON multi-source ranked playlist",
              "# Per-channel order: STRONG, MEDIUM, WEAK, then UNCERTAIN.",
              "# Only URLs confirmed HTTP 404/410 on all repeated attempts are removed."]
    report_channels = []
    removed = []
    kept_url_count = 0
    for channel in channels.values():
        source_results = []
        for url, source in channel["sources"].items():
            result = results.get(url)
            if result is None:
                result = {"url": url, "attempts": 0, "successes": 0, "success_rate_pct": 0,
                          "median_response_ms": None, "tier": "NOT_TESTED_LIMIT", "details": ["test_limit"]}
            if result["tier"] == "DEAD":
                removed.append({"channel": channel["display"], "url": url, "details": result["details"]})
                continue
            source_results.append({**result, "directives": source["directives"]})

        order = {"STRONG": 0, "MEDIUM": 1, "WEAK": 2, "UNCERTAIN": 3, "NOT_TESTED_LIMIT": 4}
        source_results.sort(key=lambda x: (
            order.get(x["tier"], 5),
            x["median_response_ms"] if x["median_response_ms"] is not None else 10**12
        ))
        if source_results:
            for source in source_results:
                output.append(channel["extinf"])
                output.append(f"#PLAYON-SOURCE-TIER:{source['tier']}|success={source['successes']}/{REPEATS}|median_ms={source['median_response_ms']}")
                output.extend(source["directives"])
                output.append(source["url"])
                kept_url_count += 1
        report_channels.append({
            "channel": channel["display"],
            "tvg_id": channel["attrs"].get("tvg-id", ""),
            "tvg_name": channel["attrs"].get("tvg-name", channel["display"]),
            "logo": channel["attrs"].get("tvg-logo", ""),
            "source_count_input": len(channel["sources"]),
            "source_count_kept": len(source_results),
            "sources": [{k: v for k, v in s.items() if k != "directives"} for s in source_results],
        })

    new_content = "\n".join(output) + "\n"
    if new_content != original:
        BACKUPS.mkdir(exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-UTC")
        shutil.copy2(PLAYLIST, BACKUPS / f"temporay-before-rank-{stamp}.m3u")
        PLAYLIST.write_text(new_content, encoding="utf-8")

    REPORTS.mkdir(exist_ok=True)
    now = datetime.now(timezone.utc).isoformat()
    summary = {
        "generated_at_utc": now,
        "input_file": PLAYLIST.name,
        "output_file": PLAYLIST.name,
        "repeats_per_url": REPEATS,
        "timeout_seconds": TIMEOUT,
        "channels": len(channels),
        "unique_urls_found": len(all_urls),
        "unique_urls_tested": len(to_test),
        "urls_over_test_limit": max(0, len(all_urls) - len(to_test)),
        "urls_kept": kept_url_count,
        "confirmed_dead_urls_removed": len(removed),
        "strong": sum(r["tier"] == "STRONG" for r in results.values()),
        "medium": sum(r["tier"] == "MEDIUM" for r in results.values()),
        "weak": sum(r["tier"] == "WEAK" for r in results.values()),
        "uncertain_retained": sum(r["tier"] in ("UNCERTAIN", "NOT_TESTED_LIMIT") for r in results.values()),
        "removed": removed,
        "channel_results": report_channels,
        "limitations": [
            "Latency is measured from the GitHub Actions runner, not the viewer's ISP or device.",
            "HTTP/HLS checks do not prove full video playback or guarantee sub-3-second startup.",
            "Only a URL returning HTTP 404/410 on all repeated attempts is removed; timeouts and other errors are retained as uncertain.",
            "Check stream usage rights and regional availability separately."
        ]
    }
    JSON_REPORT.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md = [
        "# PlayON temporary playlist ranking", "",
        f"- Generated UTC: {now}",
        f"- Channels grouped: {len(channels)}",
        f"- Unique URLs found: {len(all_urls)}",
        f"- URLs tested: {len(to_test)}",
        f"- Kept URLs: {kept_url_count}",
        f"- Strong (3/3): {summary['strong']}",
        f"- Medium (2/3): {summary['medium']}",
        f"- Weak (1/3): {summary['weak']}",
        f"- Uncertain retained: {summary['uncertain_retained']}",
        f"- Confirmed dead and removed: {len(removed)}", "",
        "## Ranking policy",
        "- STRONG: passed all 3 checks; ordered by median response time.",
        "- MEDIUM: passed 2 of 3 checks.",
        "- WEAK: passed 1 of 3 checks.",
        "- UNCERTAIN: no successful check, but not confirmed dead; retained at the bottom.",
        "- DEAD: HTTP 404/410 on all 3 checks; removed.", "",
        "## Limitations",
    ] + [f"- {item}" for item in summary["limitations"]] + [""]
    MD_REPORT.write_text("\n".join(md), encoding="utf-8")
    print(f"Ranked {len(all_urls)} URLs across {len(channels)} channels; kept {kept_url_count}; removed {len(removed)} confirmed dead URLs.")

if __name__ == "__main__":
    main()
