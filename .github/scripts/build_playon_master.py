#!/usr/bin/env python3
"""Build PlayON.m3u from all-server candidates, following temporay.m3u channel order."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from urllib.parse import urljoin, urlparse
import json, re, statistics, time

ROOT = Path(__file__).resolve().parents[2]
TEMP = ROOT / "temporay.m3u"
CANDIDATES = ROOT / "master-all-servers-playon.m3u"
OUT = ROOT / "PlayON.m3u"
REPORT = ROOT / "reports" / "playon-master-latest.json"
OVERRIDES_FILE = ROOT / "playon-primary-overrides.json"
REPEATS, WORKERS, TIMEOUT = 3, 24, 7
MAX_URLS, MAX_BYTES = 6000, 65536
HEADERS = {"User-Agent": "PlayON-Master-Builder/1.0", "Accept": "*/*", "Range": "bytes=0-65535"}

def attrs(line):
    return dict(re.findall(r'([\w-]+)="([^"]*)"', line))

def norm(s):
    return re.sub(r"[\W_]+", "", (s or "").casefold(), flags=re.UNICODE)

def canonical_channel_name(value):
    key = norm(value)
    aliases = {
        "ekattorhd": "ekattortv", "ekattortv": "ekattortv",
        "maasranga": "maasranga", "maasrangatv": "maasranga",
        "channel9": "channel9", "channel9hd": "channel9",
        "channeli": "channeli",
    }
    return aliases.get(key, key)

def channel_key(meta):
    return canonical_channel_name(meta.get("tvg-name") or meta.get("display") or meta.get("tvg-id"))

def load_primary_overrides():
    if not OVERRIDES_FILE.exists():
        return {}
    data = json.loads(OVERRIDES_FILE.read_text(encoding="utf-8"))
    return {canonical_channel_name(item.get("name", "")): item
            for item in data.get("channels", [])
            if canonical_channel_name(item.get("name", "")) and
            (item.get("primary_url", "").lower().startswith(("http://", "https://")))}

def rank_and_select_sources(results):
    # Preserve the builder's existing ranking for every channel without an
    # explicit override. Only the four configured override channels are pinned.
    pinned = next((r for r in results if r.get("pinned_primary") and r["tier"] != "DEAD"), None)
    if not any(r.get("pinned_primary") for r in results):
        results.sort(key=lambda x: (
            ["STRONG", "MEDIUM", "WEAK", "UNCERTAIN", "DEAD"].index(x["tier"]),
            0 if (x.get("tier") == "STRONG" and
                  ("aynaott" in (x.get("server") or "").casefold() or
                   "ayna" in (x.get("server") or "").casefold())) else 1,
            x["median_ms"] if x["median_ms"] is not None else 10**12
        ))
        viable = [r for r in results if r["tier"] != "DEAD"]
        selected = []
        for tier in ("STRONG", "MEDIUM"):
            match = next((r for r in viable if r["tier"] == tier and r not in selected), None)
            if match:
                selected.append(match)
        third = next((r for r in viable if r["tier"] in ("WEAK", "UNCERTAIN") and r not in selected), None)
        if third:
            selected.append(third)
        for result in viable:
            if len(selected) >= 3:
                break
            if result not in selected:
                selected.append(result)
        return results, selected

    results.sort(key=lambda r: (
        0 if r.get("pinned_primary") and r["tier"] != "DEAD" else 1,
        ["STRONG", "MEDIUM", "WEAK", "UNCERTAIN", "DEAD"].index(r["tier"]),
        r["median_ms"] if r["median_ms"] is not None else 10**12
    ))
    viable = [r for r in results if r["tier"] != "DEAD"]
    selected = [pinned] if pinned else []
    for tier in ("STRONG", "MEDIUM"):
        match = next((r for r in viable if r["tier"] == tier and r not in selected), None)
        if match:
            selected.append(match)
    third = next((r for r in viable if r["tier"] in ("WEAK", "UNCERTAIN") and r not in selected), None)
    if third:
        selected.append(third)
    for result in viable:
        if len(selected) >= 3:
            break
        if result not in selected:
            selected.append(result)
    return results, selected

def parse_temp(text):
    rows, ext = [], None
    for raw in text.replace("\r", "").splitlines():
        line = raw.strip()
        if line.startswith("#EXTINF"):
            ext = line
        elif ext and line.lower().startswith(("http://", "https://")):
            a = attrs(ext)
            display = ext.rsplit(",", 1)[-1].strip() if "," in ext else a.get("tvg-name", "")
            rows.append({"extinf": ext, "attrs": a, "display": display, "key": channel_key({**a, "display": display}), "url": line})
            ext = None
    return rows

def parse_candidates(text):
    channels, current = [], None
    for raw in text.replace("\r", "").splitlines():
        line = raw.strip()
        if line.startswith("#EXTINF"):
            a = attrs(line)
            display = line.rsplit(",", 1)[-1].strip() if "," in line else a.get("tvg-name", "Unknown")
            current = {"extinf": line, "attrs": a, "display": display, "sources": []}
            channels.append(current)
        elif current and line.startswith("#PLAYON-SOURCE:"):
            payload = line.split(":", 1)[1]
            if "|" in payload:
                server, url = payload.split("|", 1)
                if url.strip().lower().startswith(("http://", "https://")):
                    current["sources"].append({"server": server.strip(), "url": url.strip()})
        elif current and line.lower().startswith(("http://", "https://")):
            current["sources"].append({"server": "Unlabelled", "url": line})
    return channels

def fetch(url):
    req = Request(url, headers=HEADERS)
    start = time.perf_counter()
    with urlopen(req, timeout=TIMEOUT) as response:
        data = response.read(MAX_BYTES)
        elapsed = (time.perf_counter() - start) * 1000
        if not 200 <= response.status < 300 or not data:
            raise RuntimeError(f"http_{response.status}_empty")
        content_type = response.headers.get("Content-Type", "").split(";", 1)[0].strip().lower()
        return data, elapsed, content_type

def validate_payload(data, content_type):
    if not data:
        return False, "empty_response"
    sample = data[:1024].lstrip().lower()
    if data.lstrip().startswith(b"#EXTM3U"):
        return True, "hls_manifest"
    if content_type in ("text/html", "application/xhtml+xml", "application/json", "text/json"):
        return False, "invalid_content_type_" + content_type.replace("/", "_")
    if sample.startswith((b"<!doctype html", b"<html", b"<head", b"<body", b"<script")):
        return False, "html_error_page"
    if sample.startswith((b"{", b"[")):
        return False, "json_error_payload"
    # Common direct-stream signatures: MPEG-TS, MP4, ID3, FLV, Ogg, WebM, WAV/AVI.
    has_media_signature = (
        (len(data) > 188 and data[0] == 0x47 and data[188] == 0x47)
        or b"ftyp" in data[:32]
        or data.startswith((b"ID3", b"FLV", b"OggS", b"RIFF", b"\x1aE\xdf\xa3"))
    )
    if has_media_signature:
        return True, "media_signature"
    if content_type.startswith(("video/", "audio/")):
        return True, "media_content_type"
    # Reject readable error pages even when a server labels them octet-stream.
    text_sample = data[:1024]
    if b"\x00" not in text_sample:
        printable = sum(byte in (9, 10, 13) or 32 <= byte <= 126 for byte in text_sample)
        if text_sample and printable / len(text_sample) > 0.92:
            return False, "plain_text_error_response"
    if content_type.startswith("text/"):
        return False, "unexpected_text_response"
    if content_type in ("application/octet-stream", "application/vnd.apple.mpegurl",
                        "application/x-mpegurl", "application/dash+xml"):
        return True, "media_content_type"
    return False, "unrecognized_response"
def probe_once(url):
    try:
        data, elapsed, content_type = fetch(url)
        valid, reason = validate_payload(data, content_type)
        if not valid:
            return False, False, elapsed, reason
        if data.lstrip().startswith(b"#EXTM3U"):
            lines = [x.strip() for x in data.decode("utf-8", "replace").splitlines()
                     if x.strip() and not x.lstrip().startswith("#")]
            if not lines:
                return False, False, elapsed, "empty_hls"
            child = urljoin(url, lines[0])
            child_data, child_ms, child_type = fetch(child)
            elapsed += child_ms
            child_valid, child_reason = validate_payload(child_data, child_type)
            if not child_valid:
                return False, False, elapsed, f"invalid_hls_child_{child_reason}"
            if child_data.lstrip().startswith(b"#EXTM3U"):
                parts = [x.strip() for x in child_data.decode("utf-8", "replace").splitlines()
                         if x.strip() and not x.lstrip().startswith("#")]
                if parts:
                    segment_data, seg_ms, segment_type = fetch(urljoin(child, parts[0]))
                    elapsed += seg_ms
                    segment_valid, segment_reason = validate_payload(segment_data, segment_type)
                    if not segment_valid:
                        return False, False, elapsed, f"invalid_segment_{segment_reason}"
        return True, False, elapsed, "passed"
    except HTTPError as e:
        return False, e.code in (404, 410), None, f"http_{e.code}"
    except Exception as e:
        msg = str(e).lower()
        dead = "http_404" in msg or "http_410" in msg
        return False, dead, None, type(e).__name__

def test_source(source):
    samples, details, dead_count = [], [], 0
    for _ in range(REPEATS):
        ok, dead, ms, detail = probe_once(source["url"])
        details.append(detail)
        if ok and ms is not None:
            samples.append(ms)
        if dead:
            dead_count += 1
    if len(samples) == 3:
        tier = "STRONG"
    elif len(samples) == 2:
        tier = "MEDIUM"
    elif len(samples) == 1:
        tier = "WEAK"
    elif dead_count == REPEATS:
        tier = "DEAD"
    else:
        tier = "UNCERTAIN"
    return {**source, "tier": tier, "successes": len(samples),
            "median_ms": round(statistics.median(samples), 1) if samples else None,
            "details": details}

def safe(s):
    return (s or "").replace('"', "'").replace("\r", " ").replace("\n", " ").strip()

def main():
    if not TEMP.exists() or not CANDIDATES.exists():
        raise SystemExit("Required input missing: temporay.m3u or master-all-servers-playon.m3u")
    temp_order = parse_temp(TEMP.read_text(encoding="utf-8-sig", errors="replace"))
    candidate_channels = parse_candidates(CANDIDATES.read_text(encoding="utf-8-sig", errors="replace"))
    if not candidate_channels:
        raise SystemExit("No channels/sources found in all-server candidate playlist.")

    order = {}
    for row in temp_order:
        if row["key"] and row["key"] not in order:
            order[row["key"]] = len(order)

    grouped = {}
    for channel in candidate_channels:
        meta = channel["attrs"]
        key = channel_key({**meta, "display": channel["display"]})
        if not key:
            continue
        item = grouped.setdefault(key, {"extinf": channel["extinf"], "attrs": meta,
                                        "display": channel["display"], "sources": []})
        if not item["attrs"].get("tvg-logo") and meta.get("tvg-logo"):
            item["attrs"]["tvg-logo"] = meta["tvg-logo"]
        seen = {s["url"].strip() for s in item["sources"]}
        for source in channel["sources"]:
            url = source["url"].strip()
            if url and url not in seen:
                seen.add(url)
                item["sources"].append(source)

    # temporay.m3u is both the channel-order reference and a real source list.
    # Include its tested URLs even when a channel is absent from the all-server candidate file.
    for row in temp_order:
        key = row["key"]
        if not key or not row.get("url"):
            continue
        item = grouped.setdefault(key, {
            "extinf": row["extinf"], "attrs": row["attrs"],
            "display": row["display"], "sources": []
        })
        seen = {s["url"].strip() for s in item["sources"]}
        url = row["url"].strip()
        if url not in seen:
            item["sources"].append({"server": "Temporary current playlist", "url": url})

    # Apply explicit primary overrides after all candidate and temporary sources
    # have been merged, so an hourly rebuild cannot silently replace a pinned URL.
    for key, override in load_primary_overrides().items():
        item = grouped.setdefault(key, {
            "extinf": override.get("extinf") or '#EXTINF:-1 tvg-name="' + safe(override.get("name", key)) + '" group-title="Bangla",' + safe(override.get("name", key)),
            "attrs": {}, "display": override.get("name", key), "sources": []
        })
        primary_url = override["primary_url"].strip()
        existing = next((src for src in item["sources"] if src["url"].strip() == primary_url), None)
        if existing:
            existing["pinned_primary"] = True
            existing["server"] = override.get("primary_server", "AynaOTT")
        else:
            item["sources"].append({
                "server": override.get("primary_server", "AynaOTT"),
                "url": primary_url, "pinned_primary": True
            })

    jobs = []
    for key, channel in grouped.items():
        for source in channel["sources"]:
            jobs.append((key, source))
    if not jobs:
        raise SystemExit("No source URLs found; refusing to overwrite PlayON.m3u.")
    if len(jobs) > MAX_URLS:
        jobs = jobs[:MAX_URLS]

    tested = {}
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(test_source, src): (key, src) for key, src in jobs}
        for future in as_completed(futures):
            key, src = futures[future]
            tested.setdefault(key, []).append(future.result())

    ordered_keys = sorted(grouped, key=lambda k: (order.get(k, 10**9), k))
    output = ["#EXTM3U", "# PlayON all-server master playlist",
              "# Channel order follows temporay.m3u; sources ranked Strong > Medium > Weak > Uncertain.",
              "# Dead means HTTP 404/410 on all three repeated probes; uncertain sources are retained."]
    tested_tier_counts = {x: 0 for x in ("STRONG", "MEDIUM", "WEAK", "UNCERTAIN", "DEAD")}
    output_tier_counts = {x: 0 for x in ("STRONG", "MEDIUM", "WEAK", "UNCERTAIN")}
    kept_urls = 0
    pinned_primary_status = {}
    channels_with_three_sources = 0
    channels_with_fewer_than_three_sources = 0
    for key in ordered_keys:
        channel = grouped[key]
        results = tested.get(key, [])
        results, selected = rank_and_select_sources(results)
        for result in results:
            tested_tier_counts[result["tier"]] += 1

        if len(selected) == 3:
            channels_with_three_sources += 1
        elif selected:
            channels_with_fewer_than_three_sources += 1

        pinned_result = next((r for r in results if r.get("pinned_primary")), None)
        if pinned_result:
            pinned_primary_status[channel["display"]] = {
                "url": pinned_result["url"], "tier": pinned_result["tier"],
                "selected_as_primary": bool(selected and selected[0].get("pinned_primary"))
            }
        if selected:
            # Exactly one EXTINF per channel; PLAYON-SOURCE directives hold its backups.
            output.append(channel["extinf"])
        for result in selected:
            tier = result["tier"]
            output_tier_counts[tier] += 1
            kept_urls += 1
            ms = f"|median_ms={result['median_ms']}" if result["median_ms"] is not None else ""
            output.append(f"#PLAYON-SOURCE-TIER:{tier}|success={result['successes']}/3{ms}|server={safe(result['server'])}")
            output.append(f"#PLAYON-SOURCE:{safe(result['server'])}|{result['url']}")

    if kept_urls == 0:
        raise SystemExit("All sources failed or were dead; refusing to replace PlayON.m3u.")
    OUT.write_text("\n".join(output) + "\n", encoding="utf-8")
    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "channel_count": sum(bool(tested.get(k)) and any(r["tier"] != "DEAD" for r in tested[k]) for k in ordered_keys),
        "candidate_channel_count": len(ordered_keys),
        "channels_in_temporay_order": sum(k in order for k in ordered_keys),
        "channels_without_kept_sources": sum(not any(r["tier"] != "DEAD" for r in tested.get(k, [])) for k in ordered_keys),
        "tested_urls": len(jobs), "kept_urls": kept_urls,
        "channels_with_three_sources": channels_with_three_sources,
        "channels_with_fewer_than_three_sources": channels_with_fewer_than_three_sources,
        "output_tier_counts": output_tier_counts, "tested_tier_counts": tested_tier_counts,
        "dead_removed": tested_tier_counts["DEAD"],
        "policy": "Three repeated probes. Strong=3/3, Medium=2/3, Weak=1/3, Uncertain=0/3 unless confirmed HTTP 404/410 all 3 times. Uncertain retained. Output has one EXTINF per channel and up to three PLAYON-SOURCE backup directives, preferring Strong, Medium, then Weak/Uncertain. A channel gets fewer than three only when fewer than three non-dead source URLs are available.",
        "limitations": "GitHub runner network probes do not guarantee playback or viewer-side startup time. Check regional rights and real playback separately.",
        "temporary_playlist_sources_included": True,
        "primary_override_policy": "Pinned primary is listed first unless confirmed DEAD by three HTTP 404/410 probes; remaining non-dead sources are retained as backups.",
        "pinned_primary_status": pinned_primary_status
    }
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
