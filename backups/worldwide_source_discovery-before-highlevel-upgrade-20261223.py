#!/usr/bin/env python3
"""Report-only worldwide public M3U discovery and conservative stream validation.

This tool never bypasses geo-restrictions and never edits player playlists.
A single GitHub runner cannot establish worldwide availability.
"""
import ipaddress
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import re
import socket
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "reports"
API = "https://api.github.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
HEAD = {
    "User-Agent": "PlayON-Worldwide-Discovery/2.0",
    "Accept": "application/vnd.github+json",
}
if TOKEN:
    HEAD["Authorization"] = "Bearer " + TOKEN

QUERIES = [
    "iptv m3u playlist worldwide",
    "free to air tv m3u",
    "FAST channels m3u playlist",
    "international tv channels playlist m3u8",
    "public television live stream m3u8",
    "global iptv playlist",
    "open tv channels m3u",
    "europe america asia africa tv playlist",
]
MAX_REPOSITORIES = 180
MAX_PLAYLIST_FILES = 350
MAX_CANDIDATES = 400
PROBE_ATTEMPTS = 3
PROBE_GAP_SECONDS = 0.5
TIMEOUT_SECONDS = 8
PROBE_WORKERS = 8
MAX_RESPONSE_BYTES = 256 * 1024
BAD_CONTENT_MARKERS = (b"<html", b"<!doctype html", b'{"error"', b'{"message"', b"access denied")


def public_url_check(url):
    """Return a safe-to-fetch decision and a compact diagnostic reason."""
    try:
        parsed = urllib.parse.urlsplit(url)
        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            return False, "invalid_http_url"
        if parsed.username or parsed.password:
            return False, "embedded_url_credentials_blocked"
        host = parsed.hostname.rstrip(".").lower()
        if host == "localhost" or host.endswith((".local", ".internal")):
            return False, "local_hostname_blocked"
        try:
            addresses = [ipaddress.ip_address(host)]
        except ValueError:
            try:
                addresses = [
                    ipaddress.ip_address(x[4][0])
                    for x in socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
                ]
            except socket.gaierror as exc:
                return False, f"dns_resolution_failed:{exc.__class__.__name__}"
        if not addresses:
            return False, "hostname_has_no_addresses"
        if not all(address.is_global for address in addresses):
            return False, "private_or_non_global_address_blocked"
        return True, "public_http_url"
    except Exception as exc:
        return False, f"url_validation_error:{exc.__class__.__name__}"


def safe_public_url(url):
    return public_url_check(url)[0]


class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not safe_public_url(newurl):
            raise urllib.error.URLError("redirect_to_non_public_destination_blocked")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


OPENER = urllib.request.build_opener(SafeRedirect)


def get(url, extra=None, limit=MAX_RESPONSE_BYTES):
    allowed, reason = public_url_check(url)
    if not allowed:
        raise ValueError(reason)
    req = urllib.request.Request(url, headers={**HEAD, **(extra or {})})
    with OPENER.open(req, timeout=TIMEOUT_SECONDS) as response:
        body = response.read(limit + 1)
        if len(body) > limit:
            raise ValueError("response_too_large")
        return response.status, body, dict(response.headers.items())


def api(url):
    return json.loads(get(url, limit=8_000_000)[1].decode("utf-8"))


def repositories():
    found = {}
    for query in QUERIES:
        url = API + "/search/repositories?q=" + urllib.parse.quote(query + " fork:false") + "&sort=updated&order=desc&per_page=50"
        try:
            data = api(url)
            for item in data.get("items", []):
                if item.get("archived") or not item.get("full_name"):
                    continue
                key = item["full_name"].lower()
                row = found.setdefault(key, {
                    "repository": item["full_name"],
                    "url": item.get("html_url", ""),
                    "description": (item.get("description") or "")[:250],
                    "updated": item.get("updated_at", ""),
                    "stars": item.get("stargazers_count", 0),
                    "queries": [],
                })
                if query not in row["queries"]:
                    row["queries"].append(query)
        except Exception as exc:
            print("Repository search warning:", type(exc).__name__)
        time.sleep(0.2)
    return sorted(found.values(), key=lambda x: (x["updated"], x["stars"]), reverse=True)


def playlist_files(owner, repo):
    meta = api(f"{API}/repos/{owner}/{repo}")
    branch = meta.get("default_branch") or "main"
    tree = api(f"{API}/repos/{owner}/{repo}/git/trees/{urllib.parse.quote(branch, safe='')}?recursive=1")
    paths = [
        (item["path"], branch)
        for item in tree.get("tree", [])
        if item.get("type") == "blob"
        and int(item.get("size") or 0) <= 2_000_000
        and item.get("path", "").lower().endswith((".m3u", ".m3u8", ".m3u.txt", "playlist.txt"))
    ]
    return paths[:20], (meta.get("license") or {}).get("spdx_id", "UNKNOWN")


def parse_attributes(extinf):
    attrs = {}
    pattern = r"""([\w-]+)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s,]+))"""
    for match in re.finditer(pattern, extinf):
        key = match.group(1).lower()
        value = next((x for x in match.groups()[1:] if x is not None), "")
        attrs[key] = value
    return attrs


def parse_playlist(raw):
    lines = raw.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    groups, current = [], []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.upper().startswith("#EXTINF"):
            if current:
                groups.append(current)
            current = [line]
        elif current:
            current.append(line)
    if current:
        groups.append(current)

    output = []
    for group in groups:
        extinf = next((x.strip() for x in group if x.strip().upper().startswith("#EXTINF")), "")
        stream_url = next((
            x.strip() for x in reversed(group)
            if x.strip().lower().startswith(("http://", "https://")) and not x.strip().startswith("#")
        ), "")
        if not extinf or not stream_url:
            continue
        attrs = parse_attributes(extinf)
        title = extinf.rsplit(",", 1)[-1].strip() if "," in extinf else ""
        tvg_name = attrs.get("tvg-name", "")
        output.append({
            "extinf": extinf,
            "channel_name": title or tvg_name or attrs.get("tvg-id", ""),
            "tvg_name": tvg_name,
            "tvg_id": attrs.get("tvg-id", ""),
            "tvg_logo": attrs.get("tvg-logo", ""),
            "group_title": attrs.get("group-title", ""),
            "stream_url": stream_url,
        })
    return output


def media_url_from_playlist(base_url, body):
    lines = [x.strip() for x in body.decode("utf-8", "replace").splitlines() if x.strip()]
    # Prefer the first segment in a media playlist. For a master playlist, use
    # the first child variant; the caller then validates its first media segment.
    child = next((x for x in lines if not x.startswith("#")), "")
    return urllib.parse.urljoin(base_url, child) if child else ""


def validate_once(url):
    start = time.monotonic()
    code, body, headers = get(url, {"Range": "bytes=0-65535", "Accept": "*/*"})
    elapsed = time.monotonic() - start
    if not 200 <= code < 300 or not body:
        return False, "http_status_or_empty_body", elapsed
    sample = body[:512].lstrip().lower()
    if any(sample.startswith(marker) for marker in BAD_CONTENT_MARKERS):
        return False, "html_or_json_error_body", elapsed

    content_type = (headers.get("Content-Type") or headers.get("content-type") or "").lower()
    is_playlist = body.lstrip().startswith(b"#EXTM3U") or "mpegurl" in content_type
    if is_playlist:
        child_url = media_url_from_playlist(url, body)
        if not child_url:
            return False, "hls_playlist_has_no_child", elapsed
        child_code, child_body, child_headers = get(child_url, {"Range": "bytes=0-65535", "Accept": "*/*"})
        if not 200 <= child_code < 300 or not child_body:
            return False, "hls_child_playlist_failed", elapsed
        if child_body.lstrip().startswith(b"#EXTM3U"):
            segment_url = media_url_from_playlist(child_url, child_body)
            if not segment_url:
                return False, "hls_media_playlist_has_no_segment", elapsed
            seg_code, seg_body, seg_headers = get(segment_url, {"Range": "bytes=0-4095", "Accept": "*/*"}, 8192)
            if not 200 <= seg_code < 300 or len(seg_body) < 16:
                return False, "hls_segment_probe_failed", elapsed
            seg_sample = seg_body[:256].lstrip().lower()
            if any(seg_sample.startswith(marker) for marker in BAD_CONTENT_MARKERS):
                return False, "hls_segment_returned_error_page", elapsed
            return True, "hls_manifest_child_and_segment_pass", elapsed
        if len(child_body) < 16:
            return False, "hls_child_response_too_small", elapsed
        return True, "hls_manifest_and_child_pass", elapsed

    if len(body) < 16:
        return False, "media_response_too_small", elapsed
    if "text/html" in content_type or "application/json" in content_type:
        return False, "unexpected_text_content_type", elapsed
    return True, "http_media_response_pass", elapsed


def probe(url):
    samples = []
    outcomes = []
    errors = []
    for attempt in range(PROBE_ATTEMPTS):
        try:
            ok, reason, elapsed = validate_once(url)
            outcomes.append(ok)
            samples.append(round(elapsed, 3))
            errors.append(reason)
        except urllib.error.HTTPError as exc:
            outcomes.append(False)
            samples.append(round(0, 3))
            errors.append(f"http_{exc.code}")
        except ValueError as exc:
            outcomes.append(False)
            samples.append(round(0, 3))
            errors.append(str(exc)[:120])
        except Exception as exc:
            outcomes.append(False)
            samples.append(round(0, 3))
            errors.append(type(exc).__name__)
        if attempt + 1 < PROBE_ATTEMPTS:
            time.sleep(PROBE_GAP_SECONDS)

    passed = sum(outcomes)
    # DEAD requires three independent, explicit 404/410 responses.
    if passed == 0 and len(errors) == PROBE_ATTEMPTS and all(x in ("http_404", "http_410") for x in errors):
        tier = "DEAD"
    elif passed == 3:
        avg = sum(samples) / len(samples)
        tier = "STRONG" if avg <= 2.5 else "MEDIUM" if avg <= 6 else "WEAK"
    elif passed == 2:
        tier = "WEAK"
    else:
        tier = "UNCERTAIN"
    return {
        "tier": tier,
        "probe_passes": passed,
        "probe_attempts": PROBE_ATTEMPTS,
        "latency_samples_seconds": samples,
        "average_latency_seconds": round(sum(samples) / len(samples), 3),
        "probe_results": errors,
        "probe_verified": passed >= 2,
    }


COUNTRIES = {
    "in": "India", "bd": "Bangladesh", "us": "USA", "gb": "UK",
    "uk": "UK", "de": "Germany", "ae": "UAE", "sg": "Singapore",
    "jp": "Japan", "pk": "Pakistan", "lk": "Sri Lanka", "np": "Nepal",
    "au": "Australia", "ca": "Canada", "nz": "New Zealand", "za": "South Africa",
    "ng": "Nigeria", "ke": "Kenya", "gh": "Ghana", "ug": "Uganda",
    "tz": "Tanzania", "rw": "Rwanda", "fr": "France", "it": "Italy",
    "es": "Spain", "pt": "Portugal", "nl": "Netherlands", "be": "Belgium",
    "ch": "Switzerland", "at": "Austria", "se": "Sweden", "no": "Norway",
    "fi": "Finland", "dk": "Denmark", "ie": "Ireland", "tr": "Turkey",
    "sa": "Saudi Arabia", "qa": "Qatar", "kw": "Kuwait", "om": "Oman",
    "bh": "Bahrain", "il": "Israel", "kr": "South Korea", "cn": "China",
    "hk": "Hong Kong", "tw": "Taiwan", "th": "Thailand", "my": "Malaysia",
    "id": "Indonesia", "ph": "Philippines", "vn": "Vietnam", "br": "Brazil",
    "mx": "Mexico", "ar": "Argentina", "cl": "Chile", "co": "Colombia",
    "pe": "Peru", "eg": "Egypt", "ma": "Morocco",
}
COUNTRY_NAMES = {name.lower(): name for name in set(COUNTRIES.values())}


def identify_country(item):
    """Use explicit playlist metadata only; never guess from a channel brand."""
    group = (item.get("group_title") or "").strip().lower()
    if group in COUNTRY_NAMES:
        return COUNTRY_NAMES[group]
    tvg_id = (item.get("tvg_id") or "").strip().lower()
    # IPTV identifiers commonly use both domain-style (.in) and
    # hyphen-style (-in) country suffixes, e.g. dd-national-in.
    match = re.search(r"(?:^|[.-])([a-z]{2})$", tvg_id)
    suffix = match.group(1) if match else ""
    if suffix in COUNTRIES:
        return COUNTRIES[suffix]
    # Some lists put the country explicitly in group-title with a region label.
    for code, country in COUNTRIES.items():
        if group in (country.lower() + " tv", country.lower() + " channels"):
            return country
    return "Unclassified"


def write_country_playlists(candidates):
    """Publish only probe-verified streams into country-specific M3U files."""
    folder = ROOT / "playlists" / "countries"
    folder.mkdir(parents=True, exist_ok=True)
    grouped = {}
    for item in candidates:
        if not item.get("probe_verified") or item.get("tier") == "DEAD":
            continue
        country = item.get("country_category") or "Unclassified"
        grouped.setdefault(country, []).append(item)

    # Remove only files generated in this folder, so deleted categories do not linger.
    for old in folder.glob("*.m3u"):
        old.unlink()

    categories = []
    for country in sorted(grouped):
        rows = grouped[country]
        slug = re.sub(r"[^a-z0-9]+", "-", country.lower()).strip("-") or "unclassified"
        path = folder / (slug + ".m3u")
        lines = ["#EXTM3U"]
        seen_urls = set()
        for item in rows:
            url = item["stream_url"]
            if url in seen_urls:
                continue
            seen_urls.add(url)
            lines.extend([item["extinf"], url])
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        categories.append({
            "country": country,
            "slug": slug,
            "verified_channels": len(seen_urls),
            "playlist_path": str(path.relative_to(ROOT)).replace("\\\\", "/"),
            "playlist_url": f"https://raw.githubusercontent.com/Avijeet72/my-playlist/main/playlists/countries/{slug}.m3u",
            "verification_note": "Probe-verified from one runner; not proof of access from this country or worldwide.",
        })

    index = [
        "# PlayON Country-wise Passed Playlists", "",
        "Only candidates passing at least 2 of 3 media probes are included.",
        "Country labels are assigned only from explicit two-letter tvg-id country suffix (including hyphen and dot forms) or country group-title metadata.",
        "A playlist being listed under a country does not mean it was tested from that country.", "",
    ]
    for row in categories:
        index.extend([
            f"## {row['country']}",
            f"- Passed channels: {row['verified_channels']}",
            f"- Direct playlist: {row['playlist_url']}", "",
        ])
    (ROOT / "playlists" / "COUNTRY-PLAYLISTS.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    return categories


def main():
    OUT.mkdir(exist_ok=True)
    repo_rows = repositories()
    candidates, errors, seen = [], [], set()
    scanned = 0

    for repo in repo_rows[:MAX_REPOSITORIES]:
        owner, name = repo["repository"].split("/", 1)
        try:
            paths, license_id = playlist_files(owner, name)
            for path, branch in paths:
                if scanned >= MAX_PLAYLIST_FILES:
                    break
                raw_url = (
                    f"https://raw.githubusercontent.com/{owner}/{name}/"
                    f"{urllib.parse.quote(branch, safe='')}/{urllib.parse.quote(path, safe='/')}"
                )
                try:
                    raw = get(raw_url)[1].decode("utf-8-sig", "replace")
                    scanned += 1
                    for item in parse_playlist(raw):
                        normalized = re.sub(r"[^a-z0-9]", "", item["channel_name"].lower())
                        key = (item["stream_url"], normalized)
                        if key in seen:
                            continue
                        seen.add(key)
                        candidates.append({
                            **item,
                            "source_repository": repo["repository"],
                            "source_repository_url": repo["url"],
                            "source_file": path,
                            "source_file_url": f"https://github.com/{owner}/{name}/blob/{branch}/{path}",
                            "repository_license": license_id,
                            "rights_status": "PENDING_REVIEW",
                        })
                except Exception as exc:
                    errors.append({"repository": repo["repository"], "file": path, "error": type(exc).__name__})
            if scanned >= MAX_PLAYLIST_FILES:
                break
        except Exception as exc:
            errors.append({"repository": repo["repository"], "error": type(exc).__name__})

    candidates = candidates[:MAX_CANDIDATES]
    # Probe independent stream URLs concurrently, but cap workers to avoid
    # flooding public hosts. Keep the conservative 3-attempt DEAD rule.
    completed = 0
    with ThreadPoolExecutor(max_workers=PROBE_WORKERS) as pool:
        futures = {pool.submit(probe, item["stream_url"]): item for item in candidates}
        for future in as_completed(futures):
            item = futures[future]
            try:
                result = future.result()
            except Exception as exc:
                result = {
                    "tier": "UNCERTAIN",
                    "probe_passes": 0,
                    "probe_attempts": PROBE_ATTEMPTS,
                    "latency_samples_seconds": [],
                    "average_latency_seconds": 0,
                    "probe_results": [type(exc).__name__],
                    "probe_verified": False,
                }
            item.update(result)
            item["global_access_status"] = "GLOBAL_ACCESS_UNVERIFIED"
            item["regional_checks"] = {
                "india": "NOT_TESTED_SEPARATELY",
                "bangladesh": "NOT_TESTED_SEPARATELY",
                "singapore": "NOT_TESTED_SEPARATELY",
                "uk": "NOT_TESTED_SEPARATELY",
                "usa": "NOT_TESTED_SEPARATELY",
                "germany": "NOT_TESTED_SEPARATELY",
                "uae": "NOT_TESTED_SEPARATELY",
                "japan": "NOT_TESTED_SEPARATELY",
            }
            item["approval_status"] = "PENDING_MANUAL_REVIEW" if item["probe_verified"] else "DO_NOT_APPROVE"
            item["country_category"] = identify_country(item)
            completed += 1
            if completed % 25 == 0 or completed == len(candidates):
                print(f"Validated {completed}/{len(candidates)} worldwide candidates")

    tiers = ("STRONG", "MEDIUM", "WEAK", "UNCERTAIN", "DEAD")
    counts = {tier: sum(x["tier"] == tier for x in candidates) for tier in tiers}
    country_categories = write_country_playlists(candidates)
    now = datetime.now(timezone.utc).isoformat()
    status = {
        "status": "success",
        "generated_at_utc": now,
        "repositories_found": len(repo_rows),
        "repositories_scanned": min(MAX_REPOSITORIES, len(repo_rows)),
        "playlist_files_scanned": scanned,
        "candidates": len(candidates),
        "quality_counts": counts,
        "probe_verified": sum(x["probe_verified"] for x in candidates),
        "global_access_verified": 0,
        "global_access_unverified": len(candidates),
        "country_categories": len(country_categories),
        "country_playlist_channels": sum(x["verified_channels"] for x in country_categories),
        "regional_checks": "NOT_PERFORMED: GitHub-hosted runner is a single network region",
    }
    report = {
        **status,
        "scope": "Worldwide public GitHub M3U repository discovery",
        "candidates": candidates,
        "country_categories": country_categories,
        "scan_errors": errors[:100],
        "notice": (
            "A single-region runner cannot prove worldwide access. No geo-restrictions are bypassed. "
            "Repository visibility/license does not prove stream redistribution rights. "
            "HTTP/HLS probe success is not a full playback guarantee. Report only; player playlists are untouched."
        ),
    }
    (OUT / "worldwide-sources-latest.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    md = [
        "# PlayON Worldwide Source Discovery",
        "",
        f"- Generated UTC: {now}",
        f"- Repositories found/scanned: {len(repo_rows)}/{min(MAX_REPOSITORIES, len(repo_rows))}",
        f"- Playlist files scanned: {scanned}",
        f"- Unique channel/URL candidates: {len(candidates)}",
        f"- Probe verified (at least 2/3): {status['probe_verified']}",
        "- Worldwide access verified: 0 (regional probes not configured)",
        "",
        "## Quality counts",
    ]
    md.extend(f"- {tier}: {counts[tier]}" for tier in tiers)
    md.extend([
        "",
        "## Country-wise passed playlists",
        "Direct M3U links are generated in playlists/countries/ and indexed in playlists/COUNTRY-PLAYLISTS.md.",
        "Country classification uses explicit two-letter tvg-id suffixes (including -in and .in) or country group-title only; unmatched channels are Unclassified.",
        "Only probe-verified entries (at least 2/3 attempts) are included; regional access is still not tested.",
        "",
        "## Regional verification",
        "India, Bangladesh, Singapore, UK, USA, Germany, UAE and Japan are explicitly marked NOT TESTED.",
        "This runner is single-region. Do not interpret a successful probe as worldwide availability.",
        "",
        "## Review rules",
        "- STRONG: 3/3 media probes pass and average response time is at most 2.5 seconds.",
        "- MEDIUM: 3/3 pass and average response time is at most 6 seconds.",
        "- WEAK: 3/3 slower than 6 seconds, or 2/3 pass.",
        "- UNCERTAIN: fewer than 2/3 pass, or access/response is inconclusive.",
        "- DEAD: all 3 independent attempts explicitly return HTTP 404 or 410.",
        "- Probe verified does not mean full playback verified or rights-cleared.",
        "",
    ])
    for item in candidates:
        title = item["channel_name"] or item["tvg_name"] or "Unnamed channel"
        md.extend([
            f"## {title}",
            f"- EXTINF: {item['extinf']}",
            f"- tvg-name: {item['tvg_name'] or 'not set'}",
            f"- tvg-id: {item['tvg_id'] or 'not set'}",
            f"- Logo: {item['tvg_logo'] or 'not set'}",
            f"- Group: {item['group_title'] or 'not set'}",
            f"- Stream: {item['stream_url']}",
            f"- Tier: {item['tier']} ({item['probe_passes']}/3 passed)",
            f"- Average latency: {item['average_latency_seconds']}s",
            f"- Probe results: {', '.join(item['probe_results'])}",
            f"- Global access: {item['global_access_status']}",
            f"- Repository/license: {item['source_repository']} / {item['repository_license']}",
            f"- Playlist: {item['source_file_url']}",
            f"- Rights/review: {item['rights_status']} / {item['approval_status']}",
            "",
        ])
    (OUT / "worldwide-sources-latest.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (OUT / "worldwide-discovery-status.json").write_text(
        json.dumps(status, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Worldwide scan complete: {len(candidates)} candidates; {counts}")


if __name__ == "__main__":
    main()
