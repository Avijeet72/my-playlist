#!/usr/bin/env python3
"""Build PlayON.m3u from all-server candidates, following temporay.m3u channel order."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from urllib.parse import urljoin, urlparse
import json, re, statistics, time, shutil

MASTER_CHANNEL_ORDER = [
    "Ekattor TV", "Jamuna", "Channel 24", "Channel I", "Maasranga",
    "52 Channel", "Channel 9", "R TV", "Global TV", "Nexus TV",
    "Mohona TV", "Drama 24", "Deshi TV", "Channel S",
    "Star Jalsha HD", "Zee Bangla HD", "Colors Bangla HD"
]

ROOT = Path(__file__).resolve().parents[2]
TEMP = ROOT / "temporay.m3u"
CANDIDATES = ROOT / "master-all-servers-playon.m3u"
OUT = ROOT / "PlayON.m3u"
REPORT = ROOT / "reports" / "playon-master-latest.json"
UNVERIFIED_OUT = ROOT / "Unverified-PlayON.m3u"
BACKUP_DIR = ROOT / "backups" / "production"
REPEATS, WORKERS, TIMEOUT = 3, 24, 7
MAX_URLS, MAX_BYTES = 6000, 65536
HEADERS = {"User-Agent": "PlayON-Master-Builder/1.0", "Accept": "*/*", "Range": "bytes=0-65535"}

def attrs(line):
    return dict(re.findall(r'([\w-]+)="([^"]*)"', line))

def norm(s):
    return re.sub(r"[\W_]+", "", (s or "").casefold(), flags=re.UNICODE)

def canonical_channel_name(value):
    key = norm(value)
    # "& TV" and its quality variants are one channel identity.
    if key in ("tv", "tvhd", "tvsd", "tvlive", "tvhdlive", "tvsdlive"):
        return "andtv"
    if key == "rtv":
        return "rtv"
    # Strip quality/broadcast labels only. Keep a trailing "TV" because
    # it can be part of a legitimate channel name (e.g. Discovery TV).
    suffixes = ("ultrahd", "fullhd", "1080p", "720p", "fhd", "uhd", "4k",
                "hd", "sd", "live")
    changed = True
    while changed:
        changed = False
        for suffix in suffixes:
            if key.endswith(suffix) and len(key) > len(suffix):
                key = key[:-len(suffix)]
                changed = True
                break
    aliases = {
        "ekattor": "ekattortv", "ekattortv": "ekattortv",
        "maasranga": "maasranga", "maasrangatv": "maasranga", "channel9": "channel9",
        "channeli": "channeli", "andtv": "andtv",
        "global": "globaltv", "globaltv": "globaltv",
        "nexus": "nexustv", "nexustv": "nexustv",
        "mohona": "mohonatv", "mohonatv": "mohonatv",
        "rtv": "rtv",
    }
    return aliases.get(key, key)

def channel_key(meta):
    # Prefer the visible channel name over provider-specific tvg-name metadata.
    return canonical_channel_name(meta.get("display") or meta.get("tvg-name") or meta.get("tvg-id"))

def load_primary_overrides():
    path = ROOT / "playon-primary-overrides.json"
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    return {
        canonical_channel_name(item.get("name", "")): item
        for item in data.get("channels", [])
        if canonical_channel_name(item.get("name", ""))
        and item.get("primary_url", "").startswith(("http://", "https://"))
    }

def source_is_blocked(channel_key_value, source, overrides):
    """Apply channel-specific provider exclusions before any URL probe."""
    override = overrides.get(channel_key_value, {})
    server = (source.get("server") or "").casefold()
    url = source.get("url") or ""
    host = (urlparse(url).hostname or "").casefold()
    blocked_terms = [str(x).casefold() for x in override.get("blocked_server_terms", [])]
    blocked_domains = [str(x).casefold().lstrip(".") for x in override.get("blocked_url_domains", [])]
    blocked_fragments = [str(x).casefold() for x in override.get("blocked_url_contains", [])]
    if any(term and term in server for term in blocked_terms):
        return True
    if any(host == domain or host.endswith("." + domain) for domain in blocked_domains):
        return True
    lowered_url = url.casefold()
    return any(fragment and fragment in lowered_url for fragment in blocked_fragments)

def is_akash_go(source):
    server = (source.get("server") or "").casefold()
    url = (source.get("url") or "").casefold()
    return "akash go" in server or "akashgo" in server or "akash" in server and "gpcdn.net" in url

def rank_and_select_sources(results):
    # STRONG > MEDIUM > WEAK always. Akash Go is the sole provider exception:
    # it is placed after all non-Akash sources within its own tier.
    # AynaOTT leads the remaining non-Akash sources within each tier.
    tier_order = ["STRONG", "MEDIUM", "WEAK", "UNCERTAIN", "DEAD"]
    results.sort(key=lambda r: (
        tier_order.index(r["tier"]),
        1 if is_akash_go(r) else 0,
        0 if ("aynaott" in (r.get("server") or "").casefold() or
              "ayna" in (r.get("server") or "").casefold()) else 1,
        0 if r.get("pinned_primary") else 1,
        r["median_ms"] if r["median_ms"] is not None else 10**12
    ))
    # A pinned AynaOTT URL must pass at least 2 of 3 probes to enter
    # the production playlist. A single success is not enough to keep a
    # potentially stale primary ahead of working backup providers.
    for result in results:
        if result.get("pinned_primary") and result["tier"] == "WEAK":
            result["probe_tier"] = "WEAK"
            result["tier"] = "UNCERTAIN"
            result["details"].append("pinned_primary_requires_at_least_2_of_3")

    active = [r for r in results if r["tier"] in ("STRONG", "MEDIUM", "WEAK")]
    uncertain = [r for r in results if r["tier"] == "UNCERTAIN"]
    return results, active, uncertain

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

    # Add explicitly configured provider sources after collecting every existing source.
    # AynaOTT primaries are pinned; alternatives still pass the same three-round probe.
    primary_overrides = load_primary_overrides()
    for key, override in primary_overrides.items():
        item = grouped.get(key)
        if item is None:
            continue
        primary_url = override["primary_url"].strip()
        existing = next((src for src in item["sources"] if src["url"].strip() == primary_url), None)
        if existing:
            existing["pinned_primary"] = True
            existing["server"] = override.get("primary_server", "AynaOTT")
        else:
            item["sources"].append({
                "server": override.get("primary_server", "AynaOTT"),
                "url": primary_url,
                "pinned_primary": True
            })
        for extra in override.get("additional_sources", []):
            extra_url = str(extra.get("url", "")).strip()
            if extra_url.startswith(("http://", "https://")) and not any(
                src["url"].strip() == extra_url for src in item["sources"]
            ):
                item["sources"].append({
                    "server": str(extra.get("server") or "Alternative source"),
                    "url": extra_url
                })

    jobs = []
    for key, channel in grouped.items():
        for source in channel["sources"]:
            if not source_is_blocked(key, source, primary_overrides):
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

    fixed_order = {canonical_channel_name(name): i for i, name in enumerate(MASTER_CHANNEL_ORDER)}
    ordered_keys = sorted(grouped, key=lambda k: (
        0 if k in fixed_order else 1,
        fixed_order.get(k, 10**9),
        order.get(k, 10**9), k
    ))
    output = ["#EXTM3U",
              "# PLAYON MASTER PLAYLIST",
              "# Owner & Creator: Avijeet Kumar Roy",
              "# UNAUTHORIZED COPYING, SHARING, DISTRIBUTION OR",
              "# RESALE IS STRICTLY PROHIBITED.",
              "# Violators may face legal action and applicable",
              "# civil or criminal liability under Indian law.",
              "# All Rights Reserved.",
              "# PlayON single production master playlist",
              "# Channel order follows temporay.m3u; sources ranked Strong > Medium > Weak > Uncertain.",
              "# Dead means HTTP 404/410 on all three repeated probes; uncertain sources are retained."]
    tested_tier_counts = {x: 0 for x in ("STRONG", "MEDIUM", "WEAK", "UNCERTAIN", "DEAD")}
    output_tier_counts = {x: 0 for x in ("STRONG", "MEDIUM", "WEAK")}
    unverified_tier_counts = {"UNCERTAIN": 0}
    unverified_output = ["#EXTM3U",
                         "# PLAYON MASTER PLAYLIST",
                         "# Owner & Creator: Avijeet Kumar Roy",
                         "# UNAUTHORIZED COPYING, SHARING, DISTRIBUTION OR",
                         "# RESALE IS STRICTLY PROHIBITED.",
                         "# Violators may face legal action and applicable",
                         "# civil or criminal liability under Indian law.",
                         "# All Rights Reserved.",
                         "# Unverified PlayON sources; excluded from Active production playlist."]
    kept_urls = 0
    unverified_urls = 0
    pinned_primary_status = {}
    channels_with_three_sources = 0
    channels_with_fewer_than_three_sources = 0
    for key in ordered_keys:
        channel = grouped[key]
        results = tested.get(key, [])
        results, selected, uncertain = rank_and_select_sources(results)
        for result in results:
            tested_tier_counts[result["tier"]] += 1

        pinned_result = next((r for r in results if r.get("pinned_primary")), None)
        if pinned_result:
            pinned_primary_status[channel["display"]] = {
                "url": pinned_result["url"],
                "tier": pinned_result["tier"],
                "selected_as_primary": bool(selected and selected[0].get("pinned_primary"))
            }

        if len(selected) == 3:
            channels_with_three_sources += 1
        elif selected:
            channels_with_fewer_than_three_sources += 1

        if selected:
            # Exactly one EXTINF per channel; all non-dead verified URLs remain as failover sources.
            extinf = channel["extinf"]
            if key == "ekattortv" and "," in extinf:
                extinf = extinf.rsplit(",", 1)[0] + ",Ekattor TV"
            output.append(extinf)
        for result in selected:
            tier = result["tier"]
            output_tier_counts[tier] += 1
            kept_urls += 1
            ms = f"|median_ms={result['median_ms']}" if result["median_ms"] is not None else ""
            output.append(f"#PLAYON-SOURCE-TIER:{tier}|success={result['successes']}/3{ms}|server={safe(result['server'])}")
            output.append(f"#PLAYON-SOURCE:{safe(result['server'])}|{result['url']}")
        if uncertain:
            extinf = channel["extinf"]
            if key == "ekattortv" and "," in extinf:
                extinf = extinf.rsplit(",", 1)[0] + ",Ekattor TV"
            unverified_output.append(extinf)
            for result in uncertain:
                unverified_urls += 1
                unverified_tier_counts["UNCERTAIN"] += 1
                ms = f"|median_ms={result['median_ms']}" if result["median_ms"] is not None else ""
                unverified_output.append(f"#PLAYON-SOURCE-TIER:UNCERTAIN|success={result['successes']}/3{ms}|server={safe(result['server'])}")
                unverified_output.append(f"#PLAYON-SOURCE:{safe(result['server'])}|{result['url']}")

    if kept_urls == 0:
        raise SystemExit("All sources failed or were dead; refusing to replace PlayON.m3u.")
    # Back up the currently published playlist before replacing it.
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    if OUT.exists():
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        shutil.copy2(OUT, BACKUP_DIR / f"PlayON-before-{stamp}.m3u")
        retained_backups = sorted(
            BACKUP_DIR.glob("PlayON-before-*.m3u"),
            key=lambda path: path.stat().st_mtime,
            reverse=True
        )
        for stale_backup in retained_backups[30:]:
            stale_backup.unlink()
    OUT.write_text("\n".join(output) + "\n", encoding="utf-8")
    UNVERIFIED_OUT.write_text("\n".join(unverified_output) + "\n", encoding="utf-8")
    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "channel_count": sum(bool(tested.get(k)) and any(r["tier"] != "DEAD" for r in tested[k]) for k in ordered_keys),
        "candidate_channel_count": len(ordered_keys),
        "channels_in_temporay_order": sum(k in order for k in ordered_keys),
        "channels_without_kept_sources": sum(not any(r["tier"] != "DEAD" for r in tested.get(k, [])) for k in ordered_keys),
        "tested_urls": len(jobs), "kept_urls": kept_urls,
        "channels_with_three_sources": channels_with_three_sources,
        "channels_with_fewer_than_three_sources": channels_with_fewer_than_three_sources,
        "output_tier_counts": output_tier_counts, "unverified_tier_counts": unverified_tier_counts,
        "unverified_urls": unverified_urls, "tested_tier_counts": tested_tier_counts,
        "dead_removed": tested_tier_counts["DEAD"],
        "policy": "Three repeated probes. Strong=3/3, Medium=2/3, Weak=1/3, Uncertain=0/3 unless confirmed HTTP 404/410 all 3 times. Uncertain retained. Output has one EXTINF per channel and up to three PLAYON-SOURCE backup directives, preferring Strong, Medium, then Weak/Uncertain. A channel gets fewer than three only when fewer than three non-dead source URLs are available.",
        "limitations": "GitHub runner network probes do not guarantee playback or viewer-side startup time. Check regional rights and real playback separately.",
        "temporary_playlist_sources_included": True,
        "primary_override_policy": "Tier order is strict: STRONG, then MEDIUM, then WEAK. A pinned AynaOTT primary must pass at least 2 of 3 probes; a 1-of-3 result is downgraded to UNCERTAIN and excluded from Active-PlayON.m3u. Akash Go is the sole provider exception and is placed after non-Akash sources within its tier. Among non-Akash sources in each tier, AynaOTT leads. Uncertain sources are written only to Unverified-PlayON.m3u; Dead sources are excluded.",
        "fixed_channel_order": MASTER_CHANNEL_ORDER,
        "backup_policy": "The previous PlayON.m3u is copied to backups/production before each replacement.",
        "pinned_primary_status": pinned_primary_status
    }
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
