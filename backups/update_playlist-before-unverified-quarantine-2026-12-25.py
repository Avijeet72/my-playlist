#!/usr/bin/env python3
"""Build active-only M3U playlists from the sources in playon-sources.json."""
import concurrent.futures
import json
import os
import re
import time
import urllib.error
import urllib.request
import urllib.parse
from datetime import datetime, timezone

CONFIG_FILE = "playon-sources.json"
MANIFEST_FILE = ".playon-generated-files.txt"
WORKERS = 20
TIMEOUT = 12
RETRIES = 3
USER_AGENT = "PlayON-Playlist-Monitor/2.0"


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
            status, body, _ = fetch(url, {"Range": "bytes=0-65535"})
            if not 200 <= status < 300:
                last_error = f"http_{status}"
            elif not body:
                last_error = "empty_response"
            elif body.lstrip().startswith(b"#EXTM3U"):
                ok, reason = check_hls_child(url, body)
                if ok:
                    return index, True, "ok"
                last_error = reason
            else:
                return index, True, "ok"
        except urllib.error.HTTPError as exc:
            last_error = f"http_{exc.code}"
        except Exception as exc:
            last_error = type(exc).__name__
        if attempt + 1 < RETRIES:
            time.sleep(1.2)
    return index, False, last_error


def validate_config(config):
    playlists = config.get("playlists")
    if not isinstance(playlists, list) or not playlists:
        raise ValueError("playon-sources.json must contain a non-empty 'playlists' array")

    used_paths = set()
    for index, item in enumerate(playlists, 1):
        if not isinstance(item, dict):
            raise ValueError(f"Playlist entry #{index} must be an object")
        for key in ("source_url", "output_file", "report_file"):
            if not isinstance(item.get(key), str) or not item[key].strip():
                raise ValueError(f"Playlist entry #{index} is missing '{key}'")
        if not re.match(r"^https?://", item["source_url"], re.I):
            raise ValueError(f"Playlist entry #{index} has an invalid source_url")
        for key in ("output_file", "report_file"):
            path = item[key]
            if os.path.basename(path) != path or path in (".", ".."):
                raise ValueError(f"Use a filename only for '{key}' in entry #{index}")
            if path in used_paths:
                raise ValueError(f"Duplicate generated filename: {path}")
            used_paths.add(path)
    return playlists


def process_source(item):
    name = item.get("name") or item["output_file"]
    source_url = item["source_url"]
    output_file = item["output_file"]
    report_file = item["report_file"]

    # Source playlist hosts can temporarily reject connections (for example
    # HTTP 503 Backend.max_conn reached). Retry transient failures before
    # marking this source failed; do not discard other successfully built sources.
    source_error = "unknown"
    raw = b""
    status = 0
    for attempt in range(5):
        try:
            status, raw, _ = fetch(source_url)
            if 200 <= status < 300 and raw:
                break
            source_error = f"HTTP {status}"
        except urllib.error.HTTPError as exc:
            source_error = f"HTTP {exc.code}"
            if exc.code not in (408, 425, 429, 500, 502, 503, 504):
                break
        except Exception as exc:
            source_error = f"{type(exc).__name__}: {exc}"
        if attempt < 4:
            time.sleep(min(2 ** attempt, 12))
    if not 200 <= status < 300 or not raw:
        raise RuntimeError(
            f"Could not download source playlist {source_url} after 5 attempts ({source_error})"
        )

    source = raw.decode("utf-8-sig", errors="replace")
    header, entries = parse_playlist(source)
    if not entries:
        raise RuntimeError(f"Source playlist contains no EXTINF entries: {source_url}")

    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = [pool.submit(check_one, pair) for pair in enumerate(entries)]
        for future in concurrent.futures.as_completed(futures):
            idx, active, reason = future.result()
            results[idx] = (active, reason)

    active_entries = [entry for i, entry in enumerate(entries) if results[i][0]]
    unavailable = len(entries) - len(active_entries)

    # Safety stop: never overwrite a known-good output if a source suddenly
    # returns an implausibly low number of working channels.
    minimum_active = max(1, int(len(entries) * 0.05))
    if len(active_entries) == 0 or len(active_entries) < minimum_active:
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
        "name": name,
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "source": source_url,
        "output": output_file,
        "total": len(entries),
        "active": len(active_entries),
        "unavailable": unavailable,
        "workers": WORKERS,
        "retry_attempts": RETRIES,
        "unavailable_samples": [
            {
                "channel": next((line.rsplit(",", 1)[-1] for line in entries[i]
                                 if line.startswith("#EXTINF")), "Unknown"),
                "reason": results[i][1]
            }
            for i in range(len(entries)) if not results[i][0]
        ][:100],
    }
    with open(report_file, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(f"{name} -> {output_file}: checked {len(entries)}; "
          f"{len(active_entries)} active, {unavailable} unavailable.")
    return [output_file, report_file]


def main():
    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        config = json.load(f)
    playlists = validate_config(config)

    generated_files = []
    failures = []
    for item in playlists:
        try:
            generated_files.extend(process_source(item))
        except Exception as exc:
            name = item.get("name") or item.get("output_file", "unknown playlist")
            failures.append(f"{name}: {type(exc).__name__}: {exc}")
            print(f"ERROR: {failures[-1]}")

    # Workflow stages only files listed here, so adding a source never causes
    # the original input playlists to be accidentally committed as outputs.
    with open(MANIFEST_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(generated_files) + ("\n" if generated_files else ""))

    if failures:
        raise RuntimeError("One or more playlists failed:\n" + "\n".join(failures))
    print(f"All {len(playlists)} configured playlists processed successfully.")


if __name__ == "__main__":
    main()
