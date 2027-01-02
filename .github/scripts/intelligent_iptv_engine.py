#!/usr/bin/env python3
"""Conservative multi-source IPTV validation with quarantine outputs.

Reads only the candidate playlist. It never edits Active-PlayON.m3u or player
code. Strong/Medium sources are approved only when allowlisted and backed by
two independent passing origins. Weak/Uncertain sources are quarantined;
Dead sources are retained in a separate report for audit/recheck.
"""
from __future__ import annotations
import ipaddress, json, os, re, socket, statistics, time, urllib.error
import urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INPUT = Path(os.environ.get("PLAYON_ENGINE_INPUT", str(ROOT / "master-all-servers-playon.m3u")))
OUT = ROOT / "playlists" / "Intelligent-Engine-Approved.m3u"
UNVERIFIED_OUT = ROOT / "playlists" / "Intelligent-Engine-Unverified.m3u"
REPORT = ROOT / "reports" / "intelligent-engine-latest.json"
DEAD_REPORT = ROOT / "reports" / "intelligent-engine-dead-sources.json"
STATUS_OUT = ROOT / "playlists" / "Intelligent-Engine-Status.m3u"
DEAD_OUT = ROOT / "playlists" / "Intelligent-Engine-Dead.m3u"
TIMEOUT = 7
REPEATS = 3
WORKERS = 12
MAX_BYTES = 256 * 1024
MAX_CHANNELS = 5000
STRONG_MAX_MS = 1500
MEDIUM_MAX_MS = 4000
HEADERS = {"User-Agent": "PlayON-Intelligent-Engine/1.1", "Range": "bytes=0-262143", "Accept": "*/*"}

def allowed_hosts():
    return {x.strip().lower().rstrip(".") for x in os.environ.get("PLAYON_PUBLISH_ALLOWED_HOSTS", "").split(",") if x.strip()}

def safe_url(url):
    try:
        p = urllib.parse.urlsplit(url)
        if p.scheme not in ("http", "https") or not p.hostname or p.username or p.password:
            return False
        host = p.hostname.lower().rstrip(".")
        if host == "localhost" or host.endswith((".local", ".internal")):
            return False
        try:
            ips = [ipaddress.ip_address(host)]
        except ValueError:
            ips = [ipaddress.ip_address(x[4][0]) for x in socket.getaddrinfo(host, p.port or (443 if p.scheme == "https" else 80), type=socket.SOCK_STREAM)]
        return bool(ips) and all(x.is_global for x in ips)
    except Exception:
        return False

class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not safe_url(newurl):
            raise urllib.error.URLError("unsafe_redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)

OPENER = urllib.request.build_opener(SafeRedirect)

def fetch(url):
    if not safe_url(url):
        raise ValueError("unsafe_or_non_public_url")
    req = urllib.request.Request(url, headers=HEADERS)
    with OPENER.open(req, timeout=TIMEOUT) as r:
        data = r.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            data = data[:MAX_BYTES]
        if not 200 <= r.status < 300 or not data:
            raise ValueError("http_status_or_empty")
        return data, r.headers.get("Content-Type", "").lower()

def parse(text):
    rows, current = [], None
    for raw in text.replace("\r", "").splitlines():
        line = raw.strip()
        if line.startswith("#EXTINF"):
            name = line.rsplit(",", 1)[-1].strip() if "," in line else ""
            attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', line))
            current = {"extinf": line, "name": name or attrs.get("tvg-name", "Unknown"), "sources": []}
            rows.append(current)
        elif current and line.startswith("#PLAYON-SOURCE:"):
            payload = line.split(":", 1)[1]
            if "|" in payload:
                server, url = payload.split("|", 1)
                if url.strip().startswith(("http://", "https://")):
                    current["sources"].append({"server": server.strip(), "url": url.strip()})
        elif current and line.startswith(("http://", "https://")):
            current["sources"].append({"server": "Unlabelled", "url": line})
    return rows

def origin(url):
    p = urllib.parse.urlsplit(url)
    return (p.scheme.lower(), (p.hostname or "").lower(), p.port or (443 if p.scheme == "https" else 80))

def first_media_url(base, body):
    lines = [x.strip() for x in body.decode("utf-8", "replace").splitlines() if x.strip() and not x.lstrip().startswith("#")]
    if not lines:
        raise ValueError("empty_hls_playlist")
    return urllib.parse.urljoin(base, lines[0])

def probe(url):
    start = time.perf_counter()
    data, ctype = fetch(url)
    if data.lstrip().startswith(b"#EXTM3U"):
        target = first_media_url(url, data)
        child, child_type = fetch(target)
        if child.lstrip().startswith(b"#EXTM3U"):
            target2 = first_media_url(target, child)
            segment, _ = fetch(target2)
            if not segment or segment.lstrip().startswith(b"#EXTM3U"):
                raise ValueError("invalid_media_segment")
        elif not child:
            raise ValueError("empty_media_payload")
    elif not (ctype.startswith(("video/", "audio/", "application/octet-stream")) or data[:1] == b"\x47" or data.startswith((b"ID3", b"ftyp", b"FLV", b"OggS"))):
        raise ValueError("not_media_or_hls")
    return (time.perf_counter() - start) * 1000

def validate(source):
    timings, errors = [], []
    for _ in range(REPEATS):
        try:
            timings.append(probe(source["url"]))
        except Exception as e:
            errors.append(type(e).__name__ + ":" + str(e)[:100])
        time.sleep(0.15)
    median = round(statistics.median(timings), 1) if timings else None
    if len(timings) == REPEATS and median <= STRONG_MAX_MS:
        tier = "STRONG"
    elif len(timings) == REPEATS and median <= MEDIUM_MAX_MS:
        tier = "MEDIUM"
    elif len(timings) == REPEATS:
        tier = "WEAK"
    elif timings:
        tier = "UNCERTAIN"
    else:
        tier = "DEAD"
    return {**source, "passes": len(timings), "median_ms": median, "tier": tier, "errors": errors}

def redact(url):
    p = urllib.parse.urlsplit(url)
    return urllib.parse.urlunsplit((p.scheme, p.netloc, p.path, "REDACTED" if p.query else "", ""))

def m3u_block(row, items):
    return [row["extinf"]] + [f'#PLAYON-SOURCE:{x["server"]}|{x["url"]}' for x in items]

def main():
    if not INPUT.exists():
        raise SystemExit(f"Candidate input missing: {INPUT.name}")
    rows = parse(INPUT.read_text(encoding="utf-8-sig", errors="replace"))
    if not rows or len(rows) > MAX_CHANNELS:
        raise SystemExit("Candidate playlist empty or exceeds channel safety limit")
    candidates = []
    for row in rows:
        seen = set()
        for source in row["sources"]:
            if source["url"] not in seen:
                seen.add(source["url"])
                candidates.append((row, source))
    if not candidates:
        raise SystemExit("No source URLs in candidate playlist")

    results = {}
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(validate, source): (row, source) for row, source in candidates}
        for future in as_completed(futures):
            row, _ = futures[future]
            results.setdefault(id(row), []).append(future.result())

    allow = allowed_hosts()
    approved_lines = ["#EXTM3U", "# Strong/Medium only; allowlisted hosts and two independent origins required."]
    unverified_lines = ["#EXTM3U", "# Weak/Uncertain or not yet eligible; excluded from approved output."]
    report_rows, dead_rows = [], []
    status_lines = ["#EXTM3U", "# Latest scan of every candidate source. STATUS lines are informational."]
    dead_lines = ["#EXTM3U", "# Sources classified DEAD by the latest GitHub runner scan."]
    dead_channel_id = None
    eligible = 0
    tier_counts = {tier: 0 for tier in ("STRONG", "MEDIUM", "WEAK", "UNCERTAIN", "DEAD")}

    for row in rows:
        tested = results.get(id(row), [])
        if tested:
            status_lines.append(row["extinf"])
        for item in tested:
            tier_counts[item["tier"]] += 1
            median_label = str(item["median_ms"]) + "ms" if item["median_ms"] is not None else "NA"
            status_lines.append("#PLAYON-STATUS:" + item["tier"] + "|" + str(item["passes"]) + "/" + str(REPEATS) + "|" + median_label)
            status_lines.append("#PLAYON-SOURCE:" + item["server"] + "|" + item["url"])
            if item["tier"] == "DEAD":
                dead_rows.append({"channel": row["name"], "server": item["server"],
                                  "url": redact(item["url"]), "passes": item["passes"],
                                  "errors": item["errors"]})
                if dead_channel_id != id(row):
                    dead_lines.append(row["extinf"])
                    dead_channel_id = id(row)
                dead_lines.append("#PLAYON-SOURCE:" + item["server"] + "|" + item["url"])

        publishable = []
        for item in tested:
            host = (urllib.parse.urlsplit(item["url"]).hostname or "").lower().rstrip(".")
            if item["tier"] in ("STRONG", "MEDIUM") and host in allow:
                publishable.append(item)
        publishable.sort(key=lambda x: (0 if x["tier"] == "STRONG" else 1, x["median_ms"] or 10**9))
        independent, origins = [], set()
        for item in publishable:
            key = origin(item["url"])
            if key not in origins:
                origins.add(key)
                independent.append(item)
        channel_eligible = len(independent) >= 2
        if channel_eligible:
            eligible += 1
            approved_lines.extend(m3u_block(row, independent[:3]))

        # Preserve every non-dead candidate not actually included in approved.
        approved_urls = {x["url"] for x in (independent[:3] if channel_eligible else [])}
        quarantined = [x for x in tested if x["tier"] != "DEAD" and x["url"] not in approved_urls]
        if quarantined:
            unverified_lines.extend(m3u_block(row, quarantined))

        report_rows.append({
            "channel": row["name"], "candidate_sources": len(row["sources"]),
            "strict_pass_sources": sum(x["passes"] == REPEATS for x in tested),
            "independent_approved_origins": len(independent),
            "publish_eligible": channel_eligible,
            "sources": [{"server": x["server"], "url": redact(x["url"]),
                         "tier": x["tier"], "passes": x["passes"],
                         "median_ms": x["median_ms"], "errors": x["errors"]} for x in tested]
        })

    OUT.parent.mkdir(parents=True, exist_ok=True)
    UNVERIFIED_OUT.parent.mkdir(parents=True, exist_ok=True)
    STATUS_OUT.parent.mkdir(parents=True, exist_ok=True)
    DEAD_OUT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(approved_lines) + "\n", encoding="utf-8")
    UNVERIFIED_OUT.write_text("\n".join(unverified_lines) + "\n", encoding="utf-8")
    STATUS_OUT.write_text("\n".join(status_lines) + "\n", encoding="utf-8")
    DEAD_OUT.write_text("\n".join(dead_lines) + "\n", encoding="utf-8")
    generated = datetime.now(timezone.utc).isoformat()
    report = {
        "generated_at": generated,
        "policy": {"repeat_successes_required": REPEATS, "strong_max_median_ms": STRONG_MAX_MS,
                   "medium_max_median_ms": MEDIUM_MAX_MS, "minimum_independent_origins": 2,
                   "allowed_hosts_configured": len(allow), "unknown_hosts_publish": False,
                   "tier_note": "WEAK and UNCERTAIN are quarantined; DEAD is reported separately.",
                   "measurement_note": "GitHub runner HTTP/HLS probes are not proof of real device playback."},
        "input": INPUT.name, "channels_scanned": len(rows), "candidate_sources": len(candidates),
        "eligible_channels": eligible, "tier_counts": tier_counts,
        "approved_playlist": str(OUT.relative_to(ROOT)),
        "unverified_playlist": str(UNVERIFIED_OUT.relative_to(ROOT)),
        "status_playlist": str(STATUS_OUT.relative_to(ROOT)),
        "dead_playlist": str(DEAD_OUT.relative_to(ROOT)),
        "dead_report": str(DEAD_REPORT.relative_to(ROOT)), "channels": report_rows
    }
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    DEAD_REPORT.write_text(json.dumps({"generated_at": generated, "dead_source_count": len(dead_rows),
                                      "sources": dead_rows}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if not allow or not eligible:
        print("Strict approval gate closed; diagnostic, Unverified, and Dead outputs were still generated.")
    else:
        print(f"Strict approval passed: {eligible}/{len(rows)} channels.")
    print(f"Tier counts: {tier_counts}")
    print(f"Generated: {OUT.name}, {UNVERIFIED_OUT.name}, {STATUS_OUT.name}, {DEAD_OUT.name}, {REPORT.name}, {DEAD_REPORT.name}")

if __name__ == "__main__":
    main()
