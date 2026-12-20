#!/usr/bin/env python3
"""Build an active-only M3U from the configured PlayON source playlist."""
import concurrent.futures
import json
import os
import re
import time
import urllib.error
import urllib.request
import urllib.parse
from datetime import datetime, timezone

SOURCE_URL = "https://raw.githubusercontent.com/Avijeet72/my-playlist/refs/heads/main/Active-PlayON.m3u"
OUTPUT_FILE = "Active-PlayON.m3u"
REPORT_FILE = "playlist-report.json"
WORKERS = 20
TIMEOUT = 12
RETRIES = 3
USER_AGENT = "PlayON-Playlist-Monitor/1.0"

def fetch(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, **(headers or {})})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
        return response.status, response.read(256 * 1024), response.headers.get("Content-Type", "")

def parse_playlist(text):
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    entries, pending, header = [], [], "#EXTM3U"
    for line in lines:
        s = line.strip()
        if not s:
            continue
        if s.startswith("#EXTM3U"):
            header = line
        elif s.startswith("#EXTINF"):
            if pending:
                entries.append(pending)
            pending = [line]
        elif pending:
            pending.append(line)
        elif s.startswith("#"):
            continue
    if pending:
        entries.append(pending)
    return header, entries

def stream_url(entry):
    for line in reversed(entry):
        s = line.strip()
        if s and not s.startswith("#"):
            return s
    return None

def check_hls_child(playlist_url, body):
    """Verify at least one referenced HLS child playlist or segment."""
    text = body.decode("utf-8", errors="replace")
    child = next((line.strip() for line in text.splitlines()
                  if line.strip() and not line.lstrip().startswith("#")), None)
    if not child:
        return True, "hls_playlist_has_no_child"
    child_url = urllib.parse.urljoin(playlist_url, child)
    status, child_body, _ = fetch(child_url, {"Range": "bytes=0-65535"})
    if not 200 <= status < 300 or not child_body:
        return False, f"hls_child_http_{status}" if status else "hls_child_empty"
    if child_body.lstrip().startswith(b"#EXTM3U"):
        child_text = child_body.decode("utf-8", errors="replace")
        segment = next((line.strip() for line in child_text.splitlines()
                        if line.strip() and not line.lstrip().startswith("#")), None)
        if segment:
            segment_url = urllib.parse.urljoin(child_url, segment)
            seg_status, seg_body, _ = fetch(segment_url, {"Range": "bytes=0-65535"})
            if not 200 <= seg_status < 300 or not seg_body:
                return False, f"hls_segment_http_{seg_status}" if seg_status else "hls_segment_empty"
    return True, "ok"


def check_one(item):
    index, entry = item
    url = stream_url(entry)
    if not url or not re.match(r"^https?://", url, re.I):
        return index, False, "missing_or_invalid_url"
    last_error = "unknown"
    for attempt in range(RETRIES):
        try:
            status, body, ctype = fetch(url, {"Range": "bytes=0-65535"})
            if not 200 <= status < 300:
                last_error = f"http_{status}"
            elif not body:
                last_error = "empty_response"
            else:
                sample = body.lstrip()
                if sample.startswith(b"#EXTM3U"):
                    ok, reason = check_hls_child(url, body)
                    if ok:
                        return index, True, "ok"
                    last_error = reason
                else:
                    # Direct TS/other media streams: non-empty successful response
                    # is a basic availability signal, not a guarantee of playback.
                    return index, True, "ok"
        except urllib.error.HTTPError as exc:
            last_error = f"http_{exc.code}"
        except Exception as exc:
            last_error = type(exc).__name__
        if attempt + 1 < RETRIES:
            time.sleep(1.2)
    return index, False, last_error

def process_source(source_url, output_file, report_file):
    status, raw, _ = fetch(source_url)
    if not 200 <= status < 300 or not raw:
        raise RuntimeError(f"Could not download source playlist {source_url} (HTTP {status})")
    source = raw.decode("utf-8-sig", errors="replace")
    header, entries = parse_playlist(source)
    if not entries:
        raise RuntimeError(f"Source playlist contains no EXTINF entries: {source_url}")

    indexed = list(enumerate(entries))
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = [pool.submit(check_one, item) for item in indexed]
        for future in concurrent.futures.as_completed(futures):
            idx, active, reason = future.result()
            results[idx] = (active, reason)

    active_entries = [entry for i, entry in enumerate(entries) if results[i][0]]
    dead_entries = len(entries) - len(active_entries)

    # Never replace a generated playlist after a suspiciously low pass rate.
    if len(active_entries) == 0 or len(active_entries) < max(1, int(len(entries) * 0.05)):
        raise RuntimeError(
            f"Safety stop for {output_file}: only {len(active_entries)}/{len(entries)} streams passed. "
            "Existing generated playlist was not replaced."
        )

    output = header.rstrip() + "\n"
    for entry in active_entries:
        output += "\n".join(entry).rstrip() + "\n"

    with open(output_file, "w", encoding="utf-8", newline="\n") as f:
        f.write(output)

    report = {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "source": source_url,
        "output": output_file,
        "total": len(entries),
        "active": len(active_entries),
        "unavailable": dead_entries,
        "workers": WORKERS,
        "retry_attempts": RETRIES,
        "unavailable_samples": [
            {
                "channel": next((line.rsplit(",", 1)[-1] for line in entries[i] if line.startswith("#EXTINF")), "Unknown"),
                "reason": results[i][1]
            }
            for i in range(len(entries)) if not results[i][0]
        ][:100],
    }
    with open(report_file, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"{output_file}: checked {len(entries)} channels; {len(active_entries)} active, {dead_entries} unavailable.")


def main():
    playlists = [
        (
            "https://raw.githubusercontent.com/Avijeet72/my-playlist/refs/heads/main/Active-PlayON.m3u",
            "Active-PlayON.m3u",
            "playlist-report.json",
        ),
        (
            "https://raw.githubusercontent.com/Avijeet72/my-playlist/refs/heads/main/Tvchit.m3u",
            "Tvchit-active.m3u",
            "Tvchit-report.json",
        ),
        (
            "https://raw.githubusercontent.com/Avijeet72/my-playlist/refs/heads/main/Bypass-3.m3u",
            "Bypass-3-active.m3u",
            "Bypass-3-report.json",
        ),
        (
            "https://raw.githubusercontent.com/Avijeet72/my-playlist/refs/heads/main/neoxinic.m3u",
            "neoxinic-active.m3u",
            "neoxinic-report.json",
        ),
        (
            "https://raw.githubusercontent.com/ahan443/FreeHunter/6818129ff8cae015282f65acbf25dce1b927d673/uyycbr.m3u",
            "FreeHunter-active.m3u",
            "FreeHunter-report.json",
        ),
        (
            "https://raw.githubusercontent.com/Avijeet72/my-playlist/refs/heads/main/Rokonip.m3u",
            "Rokonip-active.m3u",
            "Rokonip-report.json",
        ),
    ]

    failures = []
    for source_url, output_file, report_file in playlists:
        try:
            process_source(source_url, output_file, report_file)
        except Exception as exc:
            failures.append(f"{output_file}: {type(exc).__name__}: {exc}")
            print(f"ERROR: {failures[-1]}")

    if failures:
        raise RuntimeError("One or more playlists failed:\n" + "\n".join(failures))



if __name__ == "__main__":
    main()
