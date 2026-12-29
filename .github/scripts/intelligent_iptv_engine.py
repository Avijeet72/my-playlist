#!/usr/bin/env python3
"""Conservative multi-source IPTV validation and gated publication.

Only reads the candidate playlist and writes a separate approved artifact/report.
It never edits Active-PlayON.m3u or any player code. Publication is fail-closed:
hosts must be explicitly allowlisted and each channel must have two independent
passing origins. This is transport validation, not a legal-rights determination.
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
REPORT = ROOT / "reports" / "intelligent-engine-latest.json"
TIMEOUT = 7
REPEATS = 3
WORKERS = 12
MAX_BYTES = 256 * 1024
MAX_CHANNELS = 5000
HEADERS = {"User-Agent": "PlayON-Intelligent-Engine/1.0", "Range": "bytes=0-262143", "Accept": "*/*"}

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
        return data, (time.perf_counter()), r.headers.get("Content-Type", "").lower()

def parse(text):
    rows, current = [], None
    for raw in text.replace("\r", "").splitlines():
        line = raw.strip()
        if line.startswith("#EXTINF"):
            name = line.rsplit(",", 1)[-1].strip() if "," in line else ""
            attrs = dict(re.findall(r'([\\w-]+)="([^"]*)"', line))
            current = {"extinf": line, "name": name or attrs.get("tvg-name", "Unknown"), "attrs": attrs, "sources": []}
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
    data, _, ctype = fetch(url)
    sample = data.lstrip()
    if sample.startswith(b"#EXTM3U"):
        target = first_media_url(url, data)
        child, _, child_type = fetch(target)
        if child.lstrip().startswith(b"#EXTM3U"):
            target2 = first_media_url(target, child)
            segment, _, seg_type = fetch(target2)
            if not segment:
                raise ValueError("empty_segment")
            if b"#EXTM3U" in segment[:32]:
                raise ValueError("nested_manifest_not_segment")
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
    return {**source, "passes": len(timings), "median_ms": round(statistics.median(timings), 1) if timings else None, "errors": errors}

def redact(url):
    p = urllib.parse.urlsplit(url)
    return urllib.parse.urlunsplit((p.scheme, p.netloc, p.path, "REDACTED" if p.query else "", ""))

def main():
    if not INPUT.exists():
        raise SystemExit(f"Candidate input missing: {INPUT.name}")
    rows = parse(INPUT.read_text(encoding="utf-8-sig", errors="replace"))
    if not rows or len(rows) > MAX_CHANNELS:
        raise SystemExit("Candidate playlist empty or exceeds channel safety limit")
    candidates = []
    for row in rows:
        seen = set()
        for s in row["sources"]:
            if s["url"] not in seen:
                seen.add(s["url"])
                candidates.append((row, s))
    if not candidates:
        raise SystemExit("No source URLs in candidate playlist")
    results = {}
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(validate, s): (r, s) for r, s in candidates}
        for f in as_completed(futures):
            row, src = futures[f]
            results.setdefault(id(row), []).append((row, f.result()))
    allow = allowed_hosts()
    output = ["#EXTM3U", "# PlayON Intelligent Engine: strict validated sources only"]
    report_rows, eligible = [], 0
    for row in rows:
        tested = results.get(id(row), [])
        passing = []
        for _, result in tested:
            host = (urllib.parse.urlsplit(result["url"]).hostname or "").lower()
            if result["passes"] == REPEATS and host in allow:
                passing.append(result)
        passing.sort(key=lambda x: x["median_ms"] if x["median_ms"] is not None else 10**9)
        distinct = []
        origins = set()
        for item in passing:
            key = origin(item["url"])
            if key not in origins:
                origins.add(key); distinct.append(item)
        ok = len(distinct) >= 2
        if ok:
            eligible += 1
            output.append(row["extinf"])
            for item in distinct[:3]:
                output.append(f'#PLAYON-SOURCE:{item["server"]}|{item["url"]}')
        report_rows.append({
            "channel": row["name"], "candidate_sources": len(row["sources"]),
            "strict_pass_sources": len(passing), "independent_origins": len(distinct),
            "publish_eligible": ok,
            "sources": [{"server": x["server"], "url": redact(x["url"]), "passes": x["passes"], "median_ms": x["median_ms"]} for _, x in tested]
        })
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "policy": {"repeat_successes_required": REPEATS, "minimum_independent_origins": 2,
                   "allowed_hosts_configured": len(allow), "unknown_hosts_publish": False,
                   "note": "Transport validation only; operator must ensure redistribution rights."},
        "input": INPUT.name, "channels_scanned": len(rows), "candidate_sources": len(candidates),
        "eligible_channels": eligible, "published": False, "channels": report_rows
    }
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # Fail closed unless explicit operator allowlist exists and at least one
    # channel has two independent fully passing sources.
    if not allow or not eligible:
        reason = "allowed-host allowlist is empty" if not allow else "no channel has two independent sources passing all three probes on allowlisted hosts"
        print(f"Strict publish skipped safely: {reason}. No approved playlist was written.")
        output_file = os.environ.get("GITHUB_OUTPUT")
        if output_file:
            with open(output_file, "a", encoding="utf-8") as handle:
                handle.write("published=false\n")
        return
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(output) + "\n", encoding="utf-8")
    report["published"] = True
    report["published_playlist"] = str(OUT.relative_to(ROOT))
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    output_file = os.environ.get("GITHUB_OUTPUT")
    if output_file:
        with open(output_file, "a", encoding="utf-8") as handle:
            handle.write("published=true\n")
    print(f"Strict publish passed: {eligible}/{len(rows)} channels -> {OUT.name}")

if __name__ == "__main__":
    main()
