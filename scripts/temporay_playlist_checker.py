#!/usr/bin/env python3
"""Conservatively check M3U URLs; remove only confirmed 404/410 streams."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
import shutil
import time
import requests

ROOT = Path(__file__).resolve().parents[1]
PLAYLIST = ROOT / "temporay.m3u"
BACKUP_DIR = ROOT / "backups"
REPORT_DIR = ROOT / "reports"
WORKERS = 20
TIMEOUT = (5, 12)
RETRIES = 2
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; PlayON-Playlist-Checker/1.0)",
    "Range": "bytes=0-1023",
    "Accept": "*/*",
}

def check_url(url):
    last_error = ""
    for attempt in range(RETRIES):
        try:
            response = requests.get(url, headers=HEADERS, timeout=TIMEOUT,
                                    allow_redirects=True, stream=True)
            status = response.status_code
            response.close()
            if status in (404, 410):
                return "dead", f"HTTP {status}"
            if 200 <= status < 300:
                return "alive", f"HTTP {status}"
            return "uncertain", f"HTTP {status}"
        except requests.RequestException as exc:
            last_error = type(exc).__name__
            if attempt + 1 < RETRIES:
                time.sleep(1.5)
    return "uncertain", last_error or "request failed"

def main():
    if not PLAYLIST.is_file():
        raise SystemExit("temporay.m3u was not found")
    original = PLAYLIST.read_text(encoding="utf-8-sig", errors="replace")
    lines = original.splitlines(keepends=True)
    urls = []
    for line in lines:
        value = line.strip()
        if value and not value.startswith("#") and value.lower().startswith(("http://", "https://")):
            urls.append(value)

    unique_urls = list(dict.fromkeys(urls))
    results = {}
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(check_url, url): url for url in unique_urls}
        for future in as_completed(futures):
            url = futures[future]
            try:
                results[url] = future.result()
            except Exception as exc:
                results[url] = ("uncertain", type(exc).__name__)

    dead = {url for url, (state, _) in results.items() if state == "dead"}
    kept_lines, removed = [], []
    for line in lines:
        value = line.strip()
        if value in dead:
            removed.append((value, results[value][1]))
        else:
            kept_lines.append(line)

    now = datetime.now(timezone.utc)
    stamp = now.strftime("%Y%m%d-%H%M%S-UTC")
    BACKUP_DIR.mkdir(exist_ok=True)
    REPORT_DIR.mkdir(exist_ok=True)
    if removed:
        shutil.copy2(PLAYLIST, BACKUP_DIR / f"temporay-{stamp}.m3u")
        PLAYLIST.write_text("".join(kept_lines), encoding="utf-8")

    alive_count = sum(1 for state, _ in results.values() if state == "alive")
    uncertain_count = sum(1 for state, _ in results.values() if state == "uncertain")
    report = [
        "# Temporary playlist health check", "",
        f"- Checked at: {now.isoformat()}",
        f"- Unique stream URLs checked: {len(unique_urls)}",
        f"- Responding: {alive_count}",
        f"- Confirmed dead and removed (HTTP 404/410): {len(removed)}",
        f"- Uncertain and retained: {uncertain_count}", "",
        "Only HTTP 404/410 URLs are removed. Timeouts, geo-blocks, rate limits and server errors are retained to avoid false removals.", "",
        "## Removed URLs",
    ]
    report.extend([f"- {url} — {reason}" for url, reason in removed] or ["- None"])
    report.extend(["", "## Uncertain URLs (retained)"])
    uncertain = [(url, reason) for url, (state, reason) in results.items() if state == "uncertain"]
    report.extend([f"- {url} — {reason}" for url, reason in uncertain] or ["- None"])
    (REPORT_DIR / "temporay-latest.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"Checked {len(unique_urls)} URLs; alive={alive_count}, removed={len(removed)}, uncertain={uncertain_count}")

if __name__ == "__main__":
    main()
