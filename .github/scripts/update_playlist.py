#!/usr/bin/env python3
"""Build active-only M3U playlists from the sources in playon-sources.json."""
import concurrent.futures
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.request
import urllib.parse
from datetime import datetime, timezone

CONFIG_FILE = "playon-sources.json"
MANIFEST_FILE = ".playon-generated-files.txt"
# Run a few playlist feeds concurrently while keeping total stream probes bounded.
# Three feed workers x (up to 24 PlayON / 12 other stream workers) avoids
# the old 49-feed serial bottleneck without flooding upstream providers.
WORKERS = 8
TIMEOUT = 12
PLAYON_WORKERS = 20
PLAYON_TIMEOUT = 6
RETRIES = 3
MAX_PARALLEL_PLAYLISTS = 5
# Process a bounded window per scheduled run. Successful feed reports become
# the resume checkpoint because source_is_due() defers them until their next cadence.
MAX_FEEDS_PER_RUN = 10
USER_AGENT = "PlayON-Playlist-Monitor/2.0"


def fetch(url, headers=None, timeout=TIMEOUT, max_bytes=8 * 1024 * 1024):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return response.status, response.read(max_bytes), response.headers.get("Content-Type", "")


# Private playlists in this repository are already present after actions/checkout.
# Read those files from the checkout instead of unauthenticated raw.githubusercontent.com.
PRIVATE_REPO_RAW_PREFIX = "https://raw.githubusercontent.com/Avijeet72/my-playlist/refs/heads/main/"


def fetch_source(url, headers=None, timeout=TIMEOUT):
    if url.startswith(PRIVATE_REPO_RAW_PREFIX):
        relative_path = urllib.parse.unquote(url[len(PRIVATE_REPO_RAW_PREFIX):].split("?", 1)[0])
        normalized = os.path.normpath(relative_path)
        if normalized.startswith("..") or os.path.isabs(normalized):
            raise ValueError("Invalid local playlist source path")
        with open(normalized, "rb") as source_file:
            return 200, source_file.read(64 * 1024 * 1024), "application/vnd.apple.mpegurl"
    return fetch(url, headers=headers, timeout=timeout, max_bytes=64 * 1024 * 1024)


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


def check_hls_child(playlist_url, body, timeout=TIMEOUT):
    """Verify at least one referenced HLS child playlist or segment."""
    text = body.decode("utf-8", errors="replace")
    child = next((line.strip() for line in text.splitlines()
                  if line.strip() and not line.lstrip().startswith("#")), None)
    if not child:
        return True, "hls_playlist_has_no_child"
    child_url = urllib.parse.urljoin(playlist_url, child)
    status, child_body, _ = fetch(child_url, {"Range": "bytes=0-65535"}, timeout=timeout)
    if not 200 <= status < 300 or not child_body:
        return False, f"hls_child_http_{status}" if status else "hls_child_empty"
    if child_body.lstrip().startswith(b"#EXTM3U"):
        child_text = child_body.decode("utf-8", errors="replace")
        segment = next((line.strip() for line in child_text.splitlines()
                        if line.strip() and not line.lstrip().startswith("#")), None)
        if segment:
            segment_url = urllib.parse.urljoin(child_url, segment)
            seg_status, seg_body, _ = fetch(segment_url, {"Range": "bytes=0-65535"}, timeout=timeout)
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
        for key in ("output_file", "report_file", "unverified_file"):
            if key == "unverified_file" and not item.get(key):
                continue
            path = item[key]
            if os.path.basename(path) != path or path in (".", ".."):
                raise ValueError(f"Use a filename only for '{key}' in entry #{index}")
            if path in used_paths:
                raise ValueError(f"Duplicate generated filename: {path}")
            used_paths.add(path)
    return playlists


QUARANTINE_FILE = "Unverified-PlayON.m3u"

def check_one_three_pass(item):
    """Classify a PlayON URL only after three independent probe attempts."""
    index, entry = item
    url = stream_url(entry)
    if not url or not re.match(r"^https?://", url, re.I):
        return index, "UNCERTAIN", ["missing_or_invalid_url"] * RETRIES, 0, 0

    details = []
    successes = 0
    dead_count = 0
    for attempt in range(RETRIES):
        try:
            status, body, _ = fetch(url, {"Range": "bytes=0-65535"}, timeout=PLAYON_TIMEOUT)
            if not 200 <= status < 300:
                detail = f"http_{status}"
                dead = status in (404, 410)
                ok = False
            elif not body:
                detail, dead, ok = "empty_response", False, False
            elif body.lstrip().startswith(b"#EXTM3U"):
                ok, detail = check_hls_child(url, body, timeout=PLAYON_TIMEOUT)
                dead = any(code in detail for code in ("http_404", "http_410"))
            else:
                ok, detail, dead = True, "ok", False
        except urllib.error.HTTPError as exc:
            detail = f"http_{exc.code}"
            dead = exc.code in (404, 410)
            ok = False
        except Exception as exc:
            detail = type(exc).__name__
            dead = False
            ok = False

        details.append(detail)
        if ok:
            successes += 1
        if dead:
            dead_count += 1
        if attempt + 1 < RETRIES:
            time.sleep(0.35)

    if successes == 3:
        tier = "STRONG"
    elif successes == 2:
        tier = "MEDIUM"
    elif successes == 1:
        tier = "WEAK"
    elif dead_count == RETRIES:
        tier = "DEAD"
    else:
        tier = "UNCERTAIN"
    return index, tier, details, successes, dead_count


def process_playon_source(item):
    """Keep only 3/3 and 2/3 sources active; retry quarantine entries every run."""
    name = item.get("name") or item["output_file"]
    source_url = item["source_url"]
    output_file = item["output_file"]
    report_file = item["report_file"]

    raw = b""
    status = 0
    source_error = "unknown"
    for attempt in range(5):
        try:
            status, raw, _ = fetch_source(source_url)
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
            f"Could not download PlayON source {source_url} after 5 attempts ({source_error})"
        )

    source_text = raw.decode("utf-8-sig", errors="replace")
    header, entries = parse_playlist(source_text)
    if not entries:
        raise RuntimeError(f"PlayON source contains no EXTINF entries: {source_url}")

    # Recheck last run's quarantine alongside the current Active list.
    # This prevents uncertain sources from being lost permanently.
    if os.path.exists(QUARANTINE_FILE):
        with open(QUARANTINE_FILE, "r", encoding="utf-8-sig", errors="replace") as f:
            _, quarantined_previous = parse_playlist(f.read())
        known = {stream_url(entry) for entry in entries if stream_url(entry)}
        for entry in quarantined_previous:
            url = stream_url(entry)
            if url and url not in known:
                entries.append(entry)
                known.add(url)

    if not entries:
        raise RuntimeError("No PlayON entries available for validation.")

    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=PLAYON_WORKERS) as pool:
        futures = [pool.submit(check_one_three_pass, pair) for pair in enumerate(entries)]
        for future in concurrent.futures.as_completed(futures):
            idx, tier, details, successes, dead_count = future.result()
            results[idx] = {
                "tier": tier, "details": details,
                "successes": successes, "dead_count": dead_count
            }

    active_entries = [
        entry for i, entry in enumerate(entries)
        if results[i]["tier"] in ("STRONG", "MEDIUM")
    ]
    quarantine_entries = [
        entry for i, entry in enumerate(entries)
        if results[i]["tier"] in ("WEAK", "UNCERTAIN")
    ]
    dead_entries = [
        entry for i, entry in enumerate(entries)
        if results[i]["tier"] == "DEAD"
    ]

    # Refuse to replace either list if the active result looks implausibly small.
    minimum_active = max(1, int(len(entries) * 0.05))
    if len(active_entries) == 0 or len(active_entries) < minimum_active:
        raise RuntimeError(
            f"Safety stop for {output_file}: only {len(active_entries)}/{len(entries)} "
            "sources passed Strong/Medium. Existing Active and Unverified playlists were not replaced."
        )

    active_output = header.rstrip() + "\n"
    for entry in active_entries:
        active_output += "\n".join(entry).rstrip() + "\n"

    quarantine_output = header.rstrip() + "\n"
    dead_output = header.rstrip() + "\n"
    for i, entry in enumerate(entries):
        if results[i]["tier"] == "DEAD":
            dead_output += "\n".join(entry).rstrip() + "\n"
            continue
        if results[i]["tier"] not in ("WEAK", "UNCERTAIN"):
            continue
        item_result = results[i]
        reason = ";".join(item_result["details"]).replace("\r", " ").replace("\n", " ")[:240]
        annotated = [line for line in entry if not line.lstrip().startswith("#PLAYON-STATUS:")]
        ext_index = next((j for j, line in enumerate(annotated)
                          if line.lstrip().startswith("#EXTINF")), None)
        if ext_index is not None:
            annotated.insert(
                ext_index + 1,
                f"#PLAYON-STATUS:{item_result['tier']}|success={item_result['successes']}/3|reason={reason}"
            )
        quarantine_output += "\n".join(annotated).rstrip() + "\n"

    with open(output_file, "w", encoding="utf-8", newline="\n") as f:
        f.write(active_output)
    with open(QUARANTINE_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(quarantine_output)

    tier_counts = {
        tier: sum(1 for result in results.values() if result["tier"] == tier)
        for tier in ("STRONG", "MEDIUM", "WEAK", "UNCERTAIN", "DEAD")
    }
    def sample_for(indices):
        samples = []
        for i in indices[:100]:
            channel = next((line.rsplit(",", 1)[-1] for line in entries[i]
                            if line.startswith("#EXTINF")), "Unknown")
            samples.append({
                "channel": channel,
                "tier": results[i]["tier"],
                "successes": results[i]["successes"],
                "details": results[i]["details"]
            })
        return samples

    report = {
        "name": name,
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "source": source_url,
        "output": output_file,
        "unverified_output": QUARANTINE_FILE,
        "total_checked": len(entries),
        "excluded_drm_dash_or_url_less": 0,  # PlayON source is not DRM-filtered here.
        "active": len(active_entries),
        "unverified": len(quarantine_entries),
        "dead_removed": len(dead_entries),
        "dead_output_count": len(dead_entries),
        "dead_samples": [
            {"channel": next((line.rsplit(",", 1)[-1] for line in entries[i]
                              if line.startswith("#EXTINF")), "Unknown"),
             "url": stream_url(entries[i])}
            for i in range(len(entries)) if results[i]["tier"] == "DEAD"
        ][:100],
        "tier_counts": tier_counts,
        "workers": PLAYON_WORKERS,
        "timeout_seconds_per_request": PLAYON_TIMEOUT,
        "probe_attempts_per_source": RETRIES,
        "active_policy": "STRONG 3/3 and MEDIUM 2/3 only",
        "quarantine_policy": "WEAK 1/3 and UNCERTAIN 0/3; rechecked on every scheduled run",
        "dead_policy": "Removed only after HTTP 404 or 410 on all three attempts",
        "unverified_samples": sample_for([
            i for i in range(len(entries))
            if results[i]["tier"] in ("WEAK", "UNCERTAIN")
        ]),
        "dead_samples": sample_for([
            i for i in range(len(entries)) if results[i]["tier"] == "DEAD"
        ]),
        "limitations": "GitHub runner HTTP/HLS checks do not prove real playback, device startup speed, or regional availability."
    }
    with open(report_file, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(
        f"{name}: checked {len(entries)}; Active {len(active_entries)}, "
        f"Unverified {len(quarantine_entries)}, Dead removed {len(dead_entries)}."
    )
    return [output_file, QUARANTINE_FILE, report_file]

def process_tiered_source(item):
    """Three-pass Strong/Medium/Weak/Uncertain/Dead scan for a separate source."""
    name = item.get("name") or item["output_file"]
    source_url = item["source_url"]
    output_file = item["output_file"]
    stem = output_file[:-4] if output_file.lower().endswith(".m3u") else output_file
    unverified_file = item.get("unverified_file") or f"{stem}-Unverified.m3u"
    dead_file = item.get("dead_file") or f"{stem}-Dead.m3u"
    report_file = item["report_file"]

    source_urls = item.get("source_urls") or [source_url]
    if not isinstance(source_urls, list) or not source_urls:
        raise ValueError(f"{name}: source_urls must be a non-empty list")

    def fetch_playlist(url):
        status, raw, source_error = 0, b"", "unknown"
        for attempt in range(5):
            try:
                status, raw, _ = fetch_source(url)
                if 200 <= status < 300 and raw:
                    return url, raw
                source_error = f"HTTP {status}"
            except urllib.error.HTTPError as exc:
                source_error = f"HTTP {exc.code}"
                if exc.code not in (408, 425, 429, 500, 502, 503, 504):
                    break
            except Exception as exc:
                source_error = f"{type(exc).__name__}: {exc}"
            if attempt < 4:
                time.sleep(min(2 ** attempt, 12))
        raise RuntimeError(f"Could not download {url} after 5 attempts ({source_error})")

    downloaded, source_file_errors = {}, {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(WORKERS, len(source_urls))) as pool:
        futures = {pool.submit(fetch_playlist, url): url for url in source_urls}
        for future in concurrent.futures.as_completed(futures):
            requested_url = futures[future]
            try:
                url, raw = future.result()
                downloaded[url] = raw
            except Exception as exc:
                source_file_errors[requested_url] = f"{type(exc).__name__}: {exc}"

    header, entries = "#EXTM3U", []
    source_file_counts = {}
    for url in source_urls:
        if url not in downloaded:
            continue
        source_text = downloaded[url].decode("utf-8-sig", errors="replace")
        source_header, source_entries = parse_playlist(source_text)
        if not source_entries:
            source_file_errors[url] = "no_EXTINF_entries"
            continue
        if not entries:
            header = source_header
        entries.extend(source_entries)
        source_file_counts[url] = len(source_entries)
    if not entries:
        raise RuntimeError(
            f"{name}: no valid EXTINF entries across {len(source_urls)} source playlists; "
            f"file_errors={len(source_file_errors)}"
        )

    # Remove repeated channel/URL pairs across the repository's many playlist
    # files before the three-pass probes. Keep the same URL if it serves a
    # genuinely different channel identity.
    raw_entry_count = len(entries)
    seen_pairs, unique_entries = set(), []
    for entry in entries:
        url = stream_url(entry) or ""
        extinf = next((line for line in entry if line.lstrip().startswith("#EXTINF")), "")
        attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', extinf))
        display = extinf.rsplit(",", 1)[-1].strip() if "," in extinf else ""
        identity = (attrs.get("tvg-id") or attrs.get("tvg-name") or display).casefold().strip()
        pair = (identity, url)
        if url and pair not in seen_pairs:
            seen_pairs.add(pair)
            unique_entries.append(entry)
    entries = unique_entries

    # Exclude DRM/ClearKey, DASH/MPD, and URL-less items for opted-in feeds.
    excluded_entries = []
    if item.get("exclude_drm", False):
        eligible_entries = []
        for entry in entries:
            entry_text = "\\n".join(entry)
            url = stream_url(entry) or ""
            has_drm_markers = re.search(
                r"#KODIPROP|#KID\\s*:|#KEY\\s*:|license_key|clearkey",
                entry_text, re.IGNORECASE
            ) is not None
            is_dash = re.search(r"\\.mpd(?:$|[?#])", url, re.IGNORECASE) is not None
            if has_drm_markers or is_dash or not url:
                excluded_entries.append(entry)
            else:
                eligible_entries.append(entry)
        entries = eligible_entries
        if not entries:
            raise RuntimeError(
                f"{name}: all entries excluded as DRM/DASH/URL-less; existing outputs were preserved."
            )

    # Recheck prior uncertain entries even if they temporarily disappear upstream.
    if os.path.exists(unverified_file):
        with open(unverified_file, "r", encoding="utf-8-sig", errors="replace") as f:
            _, previous_unverified = parse_playlist(f.read())
        known = {stream_url(entry) for entry in entries if stream_url(entry)}
        for entry in previous_unverified:
            url = stream_url(entry)
            if url and url not in known:
                entries.append(entry)
                known.add(url)

    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(WORKERS, len(entries))) as pool:
        futures = [pool.submit(check_one_three_pass, pair) for pair in enumerate(entries)]
        for future in concurrent.futures.as_completed(futures):
            idx, tier, details, successes, dead_count = future.result()
            results[idx] = {
                "tier": tier, "details": details,
                "successes": successes, "dead_count": dead_count
            }

    active_entries = [
        entry for i, entry in enumerate(entries)
        if results[i]["tier"] in ("STRONG", "MEDIUM")
    ]
    unverified_entries = [
        entry for i, entry in enumerate(entries)
        if results[i]["tier"] in ("WEAK", "UNCERTAIN")
    ]
    dead_entries = [
        entry for i, entry in enumerate(entries)
        if results[i]["tier"] == "DEAD"
    ]

    minimum_active = max(1, int(len(entries) * 0.05))
    if len(active_entries) == 0 or len(active_entries) < minimum_active:
        raise RuntimeError(
            f"Safety stop for {output_file}: only {len(active_entries)}/{len(entries)} "
            "streams passed Strong/Medium. Existing Doubo outputs were not replaced."
        )

    active_output = header.rstrip() + "\n"
    for entry in active_entries:
        active_output += "\n".join(entry).rstrip() + "\n"

    unverified_output = header.rstrip() + "\n"
    dead_output = header.rstrip() + "\n"
    for i, entry in enumerate(entries):
        if results[i]["tier"] not in ("WEAK", "UNCERTAIN"):
            continue
        item_result = results[i]
        reason = ";".join(item_result["details"]).replace("\r", " ").replace("\n", " ")[:240]
        annotated = [line for line in entry if not line.lstrip().startswith("#PLAYON-STATUS:")]
        ext_index = next((j for j, line in enumerate(annotated)
                          if line.lstrip().startswith("#EXTINF")), None)
        if ext_index is not None:
            annotated.insert(
                ext_index + 1,
                f"#PLAYON-STATUS:{item_result['tier']}|success={item_result['successes']}/3|reason={reason}"
            )
        unverified_output += "\n".join(annotated).rstrip() + "\n"

    with open(output_file, "w", encoding="utf-8", newline="\n") as f:
        f.write(active_output)
    with open(unverified_file, "w", encoding="utf-8", newline="\n") as f:
        f.write(unverified_output)
    with open(dead_file, "w", encoding="utf-8", newline="\n") as f:
        f.write(dead_output)

    tier_counts = {
        tier: sum(1 for result in results.values() if result["tier"] == tier)
        for tier in ("STRONG", "MEDIUM", "WEAK", "UNCERTAIN", "DEAD")
    }
    report = {
        "name": name,
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "source": source_url,
        "source_urls": source_urls,
        "upstream_paths": item.get("upstream_paths", []),
        "source_playlist_count": len(source_urls),
        "source_file_entry_counts": source_file_counts,
        "source_file_errors": source_file_errors,
        "source_files_loaded": len(source_file_counts),
        "source_files_failed_or_empty": len(source_file_errors),
        "output": output_file,
        "unverified_output": unverified_file,
        "dead_output": dead_file,
        "total_checked": len(entries),
        "duplicate_channel_url_entries_removed": raw_entry_count - len(entries),
        "active": len(active_entries),
        "unverified": len(unverified_entries),
        "dead_removed": len(dead_entries),
        "tier_counts": tier_counts,
        "workers": min(WORKERS, len(entries)),
        "timeout_seconds_per_request": PLAYON_TIMEOUT,
        "probe_attempts_per_source": RETRIES,
        "active_policy": "STRONG 3/3 and MEDIUM 2/3 only",
        "quarantine_policy": "WEAK 1/3 and UNCERTAIN 0/3; rechecked on every scheduled run",
        "dead_policy": "Removed only after HTTP 404 or 410 on all three attempts",
        "limitations": "GitHub runner HTTP/HLS checks do not prove real playback, device startup speed, or regional availability."
    }
    with open(report_file, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(
        f"{name}: checked {len(entries)}; Active {len(active_entries)}, "
        f"Unverified {len(unverified_entries)}, Dead removed {len(dead_entries)}."
    )
    return [output_file, unverified_file, dead_file, report_file]


def process_source(item):
    if item.get("output_file") == "Active-PlayON.m3u":
        return process_playon_source(item)
    # Apply the same three-pass stream checker to every non-PlayON feed.
    # Missing/uncertain links are quarantined; confirmed dead links get a separate report playlist.
    return process_tiered_source(item)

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
            status, raw, _ = fetch_source(source_url)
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


def git_run(args, check=True):
    """Run a git command and return its completed process."""
    return subprocess.run(
        ["git", *args], check=check, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT
    )


def publish_batch(generated_files, batch_number):
    """Commit and push only this batch's successful generated outputs."""
    playlist_files = [path for path in generated_files if str(path).lower().endswith((".m3u", ".m3u8"))]
    if playlist_files:
        subprocess.run(
            ["python3", ".github/scripts/adult_playlist_guard.py", *playlist_files],
            check=True
        )
    unique_files = list(dict.fromkeys(
        list(generated_files) + ["discovered-playlist-feeds.json",
        "playlists/Quarantined-Adult-PlayON.m3u"]
    ))
    with open(MANIFEST_FILE, "w", encoding="utf-8") as manifest:
        manifest.write("\n".join(unique_files) + ("\n" if unique_files else ""))

    if not unique_files:
        print(f"BATCH {batch_number}: no successful outputs to publish.")
        return

    for path in unique_files:
        if not os.path.isfile(path):
            raise RuntimeError(f"Expected generated output is missing: {path}")
        git_run(["add", "-f", "--", path])

    staged = git_run(["diff", "--cached", "--quiet"], check=False)
    if staged.returncode == 0:
        print(f"BATCH {batch_number}: no playlist changes to commit.")
        return

    git_run(["config", "user.name", "github-actions[bot]"])
    git_run(["config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"])
    git_run(["commit", "-m", f"Publish successful PlayON playlist batch {batch_number}"])

    for attempt in range(1, 4):
        print(f"BATCH {batch_number}: push attempt {attempt}/3")
        git_run(["fetch", "origin", "main"])
        rebase = git_run(["rebase", "origin/main"], check=False)
        if rebase.returncode != 0:
            print(rebase.stdout)
            resolved = False
            for path in unique_files:
                conflicts = git_run(["ls-files", "-u", "--", path], check=False)
                if conflicts.stdout.strip():
                    print(f"Resolving generated playlist conflict: {path}")
                    git_run(["checkout", "--theirs", "--", path])
                    git_run(["add", "-f", "--", path])
                    resolved = True

            remaining = git_run(["ls-files", "-u"], check=False)
            if remaining.stdout.strip():
                git_run(["rebase", "--abort"], check=False)
                raise RuntimeError(
                    f"BATCH {batch_number}: non-generated-file conflict; "
                    "stopped without overwriting unrelated changes."
                )
            if not resolved:
                git_run(["rebase", "--abort"], check=False)
                raise RuntimeError(f"BATCH {batch_number}: rebase failed without a resolvable output conflict.")
            continued = git_run(["-c", "core.editor=true", "rebase", "--continue"], check=False)
            if continued.returncode != 0:
                print(continued.stdout)
                git_run(["rebase", "--abort"], check=False)
                raise RuntimeError(f"BATCH {batch_number}: could not continue safe rebase.")

        pushed = git_run(["push", "origin", "HEAD:main"], check=False)
        if pushed.returncode == 0:
            print(
                f"PUBLISHED BATCH {batch_number}: {len(unique_files)} generated files "
                "pushed to main successfully."
            )
            return
        print(pushed.stdout)
        time.sleep(2)

    raise RuntimeError(f"BATCH {batch_number}: push failed after 3 safe attempts.")


def refresh_interval_seconds(item):
    """Return the configured upstream refresh interval, or None for every-run feeds."""
    # Successful report timestamps are the resume checkpoint for rotating batches.
    # Feeds without an explicit cadence also use hourly refresh. This gives
    # every completed feed a report-based resume checkpoint instead of rescanning
    # it on every run and starving unfinished feeds.
    cadence = item.get("upstream_refresh") or "hourly"
    intervals = {
        "hourly": 60 * 60,
        "every-6-hours": 6 * 60 * 60,
        "twice-daily": 12 * 60 * 60,
        "daily": 24 * 60 * 60,
    }
    return intervals.get(cadence)


def source_is_due(item, now=None):
    """Use the last successful report timestamp to honor upstream_refresh."""
    interval = refresh_interval_seconds(item)
    if interval is None:
        return True
    report_path = item.get("report_file")
    if not report_path or not os.path.isfile(report_path):
        return True
    try:
        with open(report_path, "r", encoding="utf-8") as report_file:
            report = json.load(report_file)
        checked_at = report.get("checked_at_utc")
        if not checked_at:
            return True
        last_check = datetime.fromisoformat(checked_at.replace("Z", "+00:00"))
        if last_check.tzinfo is None:
            last_check = last_check.replace(tzinfo=timezone.utc)
        current = now or datetime.now(timezone.utc)
        return (current - last_check).total_seconds() >= interval
    except (OSError, ValueError, TypeError, json.JSONDecodeError):
        # Missing or corrupt history must never suppress a source refresh.
        return True


def main():
    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        config = json.load(f)
    discovered_path = "discovered-playlist-feeds.json"
    if os.path.isfile(discovered_path):
        with open(discovered_path, "r", encoding="utf-8") as manifest_file:
            discovered = json.load(manifest_file).get("playlists", [])
        if not isinstance(discovered, list):
            raise ValueError("Repository discovery manifest has an invalid playlists array")
        configured_urls = {item.get("source_url") for item in config.get("playlists", [])}
        added = [item for item in discovered if item.get("source_url") not in configured_urls]
        config.setdefault("playlists", []).extend(added)
        print(f"Repository auto-discovery: {len(added)} additional playlist files loaded.")
    all_playlists = validate_config(config)
    playlists = [item for item in all_playlists if item.get("enabled") is True]
    if not playlists:
        raise ValueError("No enabled playlists configured; refusing to publish an empty run.")
    print(f"Enabled source allowlist: {len(playlists)} of {len(all_playlists)} configured feeds.")

    # Rotate the starting point each UTC hour so a repeatedly failing feed
    # cannot permanently occupy the first slots and starve later feeds.
    hour_slot = int(datetime.now(timezone.utc).timestamp() // 3600)
    start_index = (hour_slot * MAX_FEEDS_PER_RUN) % len(playlists)
    rotated = list(enumerate(playlists))[start_index:] + list(enumerate(playlists))[:start_index]
    due_all = [
        (index, item) for index, item in rotated
        if source_is_due(item)
    ]
    due_playlists = due_all[:MAX_FEEDS_PER_RUN]
    deferred_due = len(due_all) - len(due_playlists)
    skipped = len(playlists) - len(due_all)
    print(
        f"Starting resumable batch: {len(due_playlists)} feeds selected "
        f"from {len(due_all)} due feeds ({len(playlists)} configured); "
        f"{deferred_due} due feeds remain for later runs and {skipped} are "
        "deferred by their upstream_refresh schedule. "
        f"Up to {MAX_PARALLEL_PLAYLISTS} feeds run concurrently. "
        f"UTC rotation slot={hour_slot}, start_index={start_index}."
    )

    if not due_playlists:
        print("ALL FEEDS CURRENT: no source is due for refresh.")
        return

    failures = []
    successful_count = 0
    with concurrent.futures.ThreadPoolExecutor(
        max_workers=min(MAX_PARALLEL_PLAYLISTS, len(due_playlists))
    ) as pool:
        future_to_item = {
            pool.submit(process_source, item): (index, item)
            for index, item in due_playlists
        }
        for future in concurrent.futures.as_completed(future_to_item):
            index, item = future_to_item[future]
            name = item.get("name") or item.get("output_file", "unknown playlist")
            try:
                # One feed-level retry for transient network failures. Stream-level
                # probes already have their own independent retry policy.
                try:
                    generated_files = future.result()
                except Exception as first_error:
                    transient = isinstance(first_error, (TimeoutError, ConnectionError, urllib.error.URLError)) or any(
                        marker in str(first_error).lower()
                        for marker in ("timed out", "timeout", "connection reset", "connection aborted",
                                       "temporary failure", "http 429", "http 500", "http 502",
                                       "http 503", "http 504")
                    )
                    if not transient:
                        raise
                    print(f"RETRY FEED [{index + 1}/{len(playlists)}]: {name}; {first_error}")
                    time.sleep(10)
                    generated_files = process_source(item)
                print(f"FINISHED [{index + 1}/{len(playlists)}]: {name}")
                # Publish each successful feed immediately; failed feeds do not
                # block successful outputs from being committed.
                publish_batch(generated_files, index + 1)
                successful_count += 1
                print(
                    f"FEED PUBLISHED [{index + 1}/{len(playlists)}]: {name}; "
                    f"{successful_count} successful feed(s) published so far."
                )
            except Exception as exc:
                message = f"{name}: {type(exc).__name__}: {exc}"
                failures.append(message)
                print(f"ERROR: {message}")

    # Keep a durable failure summary without failing the whole workflow.
    # Failed feeds retain their previous successful report timestamp, so
    # source_is_due() selects them again on the next scheduled run.
    failure_report_file = "playlist-update-failures.json"
    failure_report = {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "run_selected": len(due_playlists),
        "successful": successful_count,
        "failed": len(failures),
        "retry_policy": "Failed feeds are not given a success checkpoint and are retried on the next scheduled run.",
        "failures": failures,
    }
    with open(failure_report_file, "w", encoding="utf-8") as report_file:
        json.dump(failure_report, report_file, ensure_ascii=False, indent=2)

    # Publish the summary separately so a feed-level safety stop or upstream
    # outage does not prevent successful feeds from remaining published.
    publish_batch([failure_report_file], "failure-summary")

    if failures:
        print(
            f"BATCH PARTIAL: {successful_count}/{len(due_playlists)} feeds published; "
            f"{len(failures)} feed(s) will be retried on the next scheduled run."
        )
        for failure in failures:
            print(f"RETRY QUEUED: {failure}")
    else:
        print(
            f"BATCH SUCCESSFUL: {successful_count}/{len(due_playlists)} selected feeds "
            f"processed and individually published; {deferred_due} due feeds remain queued for later hourly runs; {skipped} feeds deferred by schedule."
        )


if __name__ == "__main__":
    main()
