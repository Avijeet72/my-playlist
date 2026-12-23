#!/usr/bin/env python3
"""Report-only worldwide public M3U discovery and conservative stream validation.

This tool never bypasses geo-restrictions and never edits player playlists.
A single GitHub runner cannot establish worldwide availability.
"""
import ipaddress
from html import unescape
from html.parser import HTMLParser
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
    "Bangladesh public television M3U IPTV playlist",
    "Bangla TV channels M3U8 public stream playlist",
    "BDIX Bangladesh TV playlist M3U",
    "USA public television FAST channels M3U playlist",
    "United States local TV M3U8 playlist",
    "UK Freeview public television M3U playlist",
    "British television channels M3U8 playlist",
    "Germany öffentlich rechtliche TV M3U playlist",
    "German television channels M3U8 playlist",
    "UAE United Arab Emirates TV M3U playlist",
    "Dubai Abu Dhabi television M3U8 playlist",
    "Japan public television channels M3U playlist",
    "Japanese TV channels M3U8 playlist",
]
COUNTRY_QUERIES = set(QUERIES[8:])

# Curated repositories supplied by the PlayON owner. These are discovery
# starting points only; every playlist file and stream is still re-parsed
# and probed before it can enter a country report.
SEED_REPOSITORIES = [
    "saeidrahmanbd/BDIX-IPTV",
    "Shadmanislam/bdiptv",
    "iptv-org/iptv",
    "Free-TV/IPTV",
    "dearbulut/iptv",
    "DuckKota/iptv",
    "abusaeeidx/Mrgify-BDIX-IPTV",
    "gnaidu05/Iptv",
    "Zaman-Topu/Ip-tv-Collection",
    "masumbill/bdiptv",
    "Mrbotrx/BDXI_KB",
    "time2shine/Rokon-IPTV",
    "tunnabri-ops/BDIX-IPTV",
    "dhrubonai/Free-BD-IPTV",
    "MohammadKobirShah/AynaOTT-M3U",
    "sm-monirulislam/AynaOTT_Auto_Update_Playlist",
    "Mrbotrx/All-FREE-TV",
    "Mrbotrx/VIP-m3u-playlist",
    "sarsx3/aladin430",
    "BuddyChewChew/app-m3u-generator",
    "CybermanXD/zio-tv-via-livetgtv",
    "judy-gotv/iptv",
    "sarsx3/tv-api",
    "slava-67/TV",
    "Romaxa55/world_ip_tv",
    "nexonic-technologies/nexonic-iptv",
    "azamstv00-cpu/Public_Iptv_Channels",
    "amazeyourself/m3u",
    "iptvorg-bd/iptvorg-bd",
]
SEED_OWNER_QUERIES = [
    "user:mahdiridoy", "user:ahan443", "user:sanjoykb",
    "user:MRM3UK", "user:shiptv75", "user:SIDDXELCE",
    "user:Tapas-Creation", "user:eishakilei-bd08",
    "user:iptvmaxmupro", "user:zmhd-cpu", "user:nafitv24-web",
    "user:srhady", "user:riponmiah11",
]
MAX_REPOSITORIES = 220
MAX_PLAYLIST_FILES = 500
MAX_EXTERNAL_PLAYLIST_FILES = 180
MAX_CANDIDATES = 800
PROBE_ATTEMPTS = 3
PROBE_GAP_SECONDS = 0.5
TIMEOUT_SECONDS = 8
PROBE_WORKERS = 10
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
        # GitHub API and its raw-content host are fixed trusted public endpoints.
        # Avoid environment-dependent DNS validation for these known hosts;
        # external stream hosts still receive full public-IP validation.
        if host in {"api.github.com", "raw.githubusercontent.com", "github.com"}:
            return True, "trusted_github_endpoint"
        try:
            addresses = [ipaddress.ip_address(host)]
        except ValueError:
            last_dns_error = None
            addresses = []
            # Short bounded DNS retries reduce false UNCERTAIN results caused by
            # transient resolver failures without adding a long channel delay.
            for dns_attempt in range(3):
                try:
                    addresses = [
                        ipaddress.ip_address(x[4][0])
                        for x in socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
                    ]
                    break
                except socket.gaierror as exc:
                    last_dns_error = exc
                    if dns_attempt < 2:
                        time.sleep(0.25 * (dns_attempt + 1))
            if not addresses:
                return False, f"dns_resolution_failed:{last_dns_error.__class__.__name__}"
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
    last_error = None
    for attempt in range(3):
        try:
            with OPENER.open(req, timeout=TIMEOUT_SECONDS) as response:
                body = response.read(limit + 1)
                if len(body) > limit:
                    # Some hosts ignore HTTP Range. Keep the bounded prefix for
                    # probes instead of incorrectly marking a live stream uncertain.
                    if extra and "Range" in extra:
                        body = body[:limit]
                    else:
                        raise ValueError("response_too_large")
                return response.status, body, dict(response.headers.items())
        except urllib.error.HTTPError as exc:
            if exc.code not in (429, 500, 502, 503, 504) or attempt == 2:
                raise
            last_error = exc
            retry_after = exc.headers.get("Retry-After", "") if exc.headers else ""
            try:
                delay = min(2.0, max(0.25, float(retry_after)))
            except (TypeError, ValueError):
                delay = 0.25 * (attempt + 1)
            time.sleep(delay)
        except (urllib.error.URLError, TimeoutError, socket.timeout) as exc:
            last_error = exc
            if attempt == 2:
                raise
            time.sleep(0.25 * (attempt + 1))
    raise last_error


def api(url):
    return json.loads(get(url, limit=8_000_000)[1].decode("utf-8"))


def repositories():
    found = {}

    # Add exact user-provided repositories first. A missing, private, renamed,
    # or deleted repository is recorded as a warning, never treated as fatal.
    for full_name in SEED_REPOSITORIES:
        try:
            item = api(f"{API}/repos/{full_name}")
            if item.get("archived") or not item.get("full_name"):
                continue
            found[item["full_name"].lower()] = {
                "repository": item["full_name"],
                "url": item.get("html_url", ""),
                "description": (item.get("description") or "")[:250],
                "updated": item.get("updated_at", ""),
                "stars": item.get("stargazers_count", 0),
                "queries": ["owner_supplied_seed"],
                "country_query_hits": [],
            }
        except Exception as exc:
            print("Seed repository warning:", full_name, type(exc).__name__)

    # Search repositories owned by the supplied GitHub accounts as well.
    for query in SEED_OWNER_QUERIES:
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
                    "country_query_hits": [],
                })
                if query not in row["queries"]:
                    row["queries"].append(query)
        except Exception as exc:
            print("Seed owner search warning:", query, type(exc).__name__)
        time.sleep(0.2)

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
                    "country_query_hits": [],
                })
                if query not in row["queries"]:
                    row["queries"].append(query)
                if query in COUNTRY_QUERIES and query not in row["country_query_hits"]:
                    row["country_query_hits"].append(query)
        except Exception as exc:
            print("Repository search warning:", type(exc).__name__)
        time.sleep(0.2)
    return sorted(
        found.values(),
        key=lambda x: (len(x["country_query_hits"]), len(x["queries"]), x["updated"], x["stars"]),
        reverse=True,
    )



class AnchorCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "a":
            href = dict(attrs).get("href")
            if href:
                self.hrefs.append(unescape(href))


def extract_m3u_urls(document):
    text = unescape(document)
    found = set(re.findall(
        r"""https?://[^\s"'<> \x60]+?\.m3u8?(?:\?[^\s"'<> \x60]*)?""",
        text,
        flags=re.IGNORECASE,
    ))
    return {url.rstrip(").,;") for url in found}


def discover_external_catalogs(errors):
    """Scrape Doubo's public M3U directory and record TVEPG as metadata-only."""
    playlist_urls = set()
    metadata_sources = []

    doubo_home = "https://doubo.tv/en/playlists/"
    try:
        _, body, _ = get(doubo_home, limit=2_000_000)
        home_html = body.decode("utf-8", "replace")
        playlist_urls.update(extract_m3u_urls(home_html))

        anchors = AnchorCollector()
        anchors.feed(home_html)
        detail_pages = set()
        for href in anchors.hrefs:
            absolute = urllib.parse.urljoin(doubo_home, href)
            parsed = urllib.parse.urlsplit(absolute)
            if (
                parsed.hostname == "doubo.tv"
                and re.fullmatch(r"/en/playlists/[a-z0-9-]+/?", parsed.path, re.I)
            ):
                detail_pages.add(absolute)

        def fetch_doubo_detail(page_url):
            try:
                _, page_body, _ = get(page_url, limit=2_000_000)
                return page_url, extract_m3u_urls(page_body.decode("utf-8", "replace")), ""
            except Exception as exc:
                return page_url, set(), type(exc).__name__

        with ThreadPoolExecutor(max_workers=8) as pool:
            futures = [
                pool.submit(fetch_doubo_detail, page)
                for page in sorted(detail_pages)[:150]
            ]
            for future in as_completed(futures):
                page_url, urls, error = future.result()
                playlist_urls.update(urls)
                if error:
                    errors.append({"source": "Doubo", "page": page_url, "error": error})

        playlist_urls = {
            url for url in playlist_urls
            if urllib.parse.urlsplit(url).hostname in {
                "cdn.jsdelivr.net", "raw.githubusercontent.com"
            }
        }
        metadata_sources.append({
            "source": "Doubo public channel directory",
            "page": doubo_home,
            "adapter": "html_country_category_language_playlist_scraper",
            "playlist_urls_discovered": len(playlist_urls),
            "status": "DISCOVERED",
            "note": "M3U candidates are parsed and media-probed independently; directory counts are not treated as verified streams.",
        })
    except Exception as exc:
        errors.append({"source": "Doubo", "error": type(exc).__name__})
        metadata_sources.append({
            "source": "Doubo public channel directory",
            "page": doubo_home,
            "adapter": "html_country_category_language_playlist_scraper",
            "playlist_urls_discovered": 0,
            "status": "FETCH_FAILED",
        })

    tvepg_page = "https://mitthu786.github.io/tvepg/"
    try:
        _, body, _ = get(tvepg_page, limit=1_000_000)
        page_text = body.decode("utf-8", "replace")
        epg_urls = sorted(set(re.findall(
            r"""https?://[^\s"'<> \x60]+?\.(?:xml|xml\.gz)(?:\?[^\s"'<> \x60]*)?""",
            unescape(page_text),
            flags=re.IGNORECASE,
        )))
        metadata_sources.append({
            "source": "TVEPG OTT EPG guide",
            "page": tvepg_page,
            "adapter": "epg_reference_discovery",
            "epg_urls": epg_urls,
            "status": "METADATA_ONLY",
            "note": "EPG endpoints provide schedule/channel metadata, not playable stream URLs. No DRM/session examples are harvested.",
        })
    except Exception as exc:
        errors.append({"source": "TVEPG", "error": type(exc).__name__})
        metadata_sources.append({
            "source": "TVEPG OTT EPG guide",
            "page": tvepg_page,
            "adapter": "epg_reference_discovery",
            "epg_urls": [],
            "status": "FETCH_FAILED",
        })

    return sorted(playlist_urls), metadata_sources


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


def normalize_channel_name(value):
    """Normalize cosmetic playlist suffixes without merging distinct channels."""
    value = (value or "").lower()
    value = re.sub(r"\b(?:2160p|1440p|1080p|720p|576p|480p|4k|hd|sd)\b", " ", value)
    value = re.sub(r"\s*\(\s*\d+\s*\)\s*$", "", value)
    return re.sub(r"[^a-z0-9]", "", value)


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


COUNTRY_ALIASES = {
    "bangladesh": ("bangladesh", "bdix"),
    "usa": ("usa", "united states", "united states of america"),
    "uk": ("uk", "united kingdom", "great britain", "britain", "england"),
    "germany": ("germany", "deutschland"),
    "uae": ("uae", "united arab emirates", "emirates"),
    "japan": ("japan"),
    "india": ("india", "bharat"),
    "italy": ("italy", "italia"),
}
COUNTRY_CHANNEL_HINTS = {
    "Bangladesh": {"btv", "btv national", "btv world", "btv chattogram", "channel i", "ntv", "somoy tv", "jamuna tv", "ekattor tv", "independent tv", "maasranga tv", "rtv", "atn bangla", "banglavision"},
    "USA": {"pbs", "pbs kids", "c span", "c span now", "nasa tv"},
    "UK": {"bbc one", "bbc two", "bbc news", "itv1", "channel 4", "channel 5", "sky news", "gb news"},
    "Germany": {"das erste", "ard", "zdf", "dw deutsch", "rtl television", "prosieben", "sat 1", "kika", "3sat"},
    "UAE": {"abu dhabi tv", "dubai tv", "sharjah tv", "ajman tv", "al emarat"},
    "Japan": {"nhk general", "nhk e", "nhk world japan", "nippon tv", "tokyo mx", "tv tokyo", "fuji tv", "tv asahi"},
}


def _normalise_country_text(value):
    return re.sub(r"[^a-z0-9]+", " ", (value or "").lower()).strip()


def _country_from_text(value):
    normalized = _normalise_country_text(value)
    if not normalized:
        return ""
    for country, aliases in COUNTRY_ALIASES.items():
        for alias in aliases:
            if re.search(r"(?<![a-z0-9])" + re.escape(alias) + r"(?![a-z0-9])", normalized):
                canonical = {
                    "bangladesh": "Bangladesh",
                    "usa": "USA",
                    "uk": "UK",
                    "germany": "Germany",
                    "uae": "UAE",
                    "japan": "Japan",
                    "india": "India",
                    "italy": "Italy",
                }
                return canonical.get(country, country.title())
    for country in set(COUNTRIES.values()):
        name = _normalise_country_text(country)
        if name and re.search(r"(?<![a-z0-9])" + re.escape(name) + r"(?![a-z0-9])", normalized):
            return country
    return ""


def classify_country(item):
    """Return country plus explainable confidence; never infer from a stream IP or bypass geo-blocks."""
    group = item.get("group_title") or ""
    country = _country_from_text(group)
    if country:
        return country, "HIGH", "explicit_country_in_group_title"

    tvg_id = (item.get("tvg_id") or "").strip().lower()
    match = re.search(r"(?:^|[.-])([a-z]{2})$", tvg_id)
    suffix = match.group(1) if match else ""
    if suffix in COUNTRIES:
        return COUNTRIES[suffix], "HIGH", "country_code_suffix_in_tvg_id"

    # Country tokens inside tvg-id are accepted only as complete tokens.
    for code in ("bd", "us", "gb", "uk", "de", "ae", "jp", "in", "it"):
        if re.search(r"(?:^|[._-])" + code + r"(?:$|[._-])", tvg_id):
            return COUNTRIES[code], "MEDIUM", "country_code_token_in_tvg_id"

    # An explicitly country-named source path or country-code playlist filename
    # is useful metadata, but weaker than the channel's own EPG metadata.
    source_file = (item.get("source_file") or "").replace("\\\\", "/")
    for part in source_file.lower().split("/"):
        stem = re.sub(r"\.(m3u8?|txt)$", "", part)
        country = _country_from_text(stem)
        if country:
            return country, "MEDIUM", "country_named_source_file"
        code = stem.strip()
        if code in ("bd", "us", "gb", "uk", "de", "ae", "jp", "in", "it"):
            return COUNTRIES[code], "MEDIUM", "country_code_source_file"

    # Carefully curated exact channel identities only; broad brand-name guesses
    # are intentionally excluded because many channels are retransmitted abroad.
    channel = _normalise_country_text(item.get("channel_name") or item.get("tvg_name") or "")
    for known_country, names in COUNTRY_CHANNEL_HINTS.items():
        if channel in {_normalise_country_text(name) for name in names}:
            return known_country, "MEDIUM", "curated_exact_channel_identity"

    return "Unclassified", "LOW", "insufficient_country_metadata"


def identify_country(item):
    return classify_country(item)[0]


def write_country_playlists(candidates):
    """Publish only probe-verified streams into country-specific M3U files."""
    folder = ROOT / "playlists" / "countries"
    folder.mkdir(parents=True, exist_ok=True)
    verified_items = [x for x in candidates if x.get("probe_verified") and x.get("tier") != "DEAD"]
    if not verified_items:
        raise RuntimeError("No probe-verified candidates; preserving previous country playlists")
    grouped = {}
    required_countries = ("Bangladesh", "USA", "UK", "Germany", "UAE", "Japan")
    for country in required_countries:
        grouped.setdefault(country, [])
    for item in candidates:
        if not item.get("probe_verified") or item.get("tier") == "DEAD":
            continue
        country = item.get("country_category") or "Unclassified"
        if item.get("country_confidence") not in ("HIGH", "MEDIUM"):
            country = "Unclassified"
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
            "playlist_status": "READY" if seen_urls else "EMPTY_AWAITING_VERIFIED_SOURCES",
            "verification_note": "Probe-verified from one runner; not proof of access from this country or worldwide.",
        })

    index = [
        "# PlayON Country-wise Passed Playlists", "",
        "Only candidates passing at least 2 of 3 media probes are included.",
        "Country classification uses explainable layers: explicit group-title and tvg-id suffix (HIGH), country tokens in tvg-id or country-named source files or curated exact channel identities (MEDIUM). Weak clues stay Unclassified.",
        "Empty country playlists are created for Bangladesh, USA, UK, Germany, UAE and Japan so their direct endpoints are ready; they are not presented as having passed channels.",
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


COUNTRY_ALIASES = {
    "bangladesh": ("bangladesh", "bdix"),
    "usa": ("usa", "united states", "united states of america"),
    "uk": ("uk", "united kingdom", "great britain", "britain", "england"),
    "germany": ("germany", "deutschland"),
    "uae": ("uae", "united arab emirates", "emirates"),
    "japan": ("japan"),
    "india": ("india", "bharat"),
    "italy": ("italy", "italia"),
}
COUNTRY_CHANNEL_HINTS = {
    "Bangladesh": {"btv", "btv national", "btv world", "btv chattogram", "channel i", "ntv", "somoy tv", "jamuna tv", "ekattor tv", "independent tv", "maasranga tv", "rtv", "atn bangla", "banglavision"},
    "USA": {"pbs", "pbs kids", "c span", "c span now", "nasa tv"},
    "UK": {"bbc one", "bbc two", "bbc news", "itv1", "channel 4", "channel 5", "sky news", "gb news"},
    "Germany": {"das erste", "ard", "zdf", "dw deutsch", "rtl television", "prosieben", "sat 1", "kika", "3sat"},
    "UAE": {"abu dhabi tv", "dubai tv", "sharjah tv", "ajman tv", "al emarat"},
    "Japan": {"nhk general", "nhk e", "nhk world japan", "nippon tv", "tokyo mx", "tv tokyo", "fuji tv", "tv asahi"},
}


def _normalise_country_text(value):
    return re.sub(r"[^a-z0-9]+", " ", (value or "").lower()).strip()


def _country_from_text(value):
    normalized = _normalise_country_text(value)
    if not normalized:
        return ""
    for country, aliases in COUNTRY_ALIASES.items():
        for alias in aliases:
            if re.search(r"(?<![a-z0-9])" + re.escape(alias) + r"(?![a-z0-9])", normalized):
                canonical = {
                    "bangladesh": "Bangladesh",
                    "usa": "USA",
                    "uk": "UK",
                    "germany": "Germany",
                    "uae": "UAE",
                    "japan": "Japan",
                    "india": "India",
                    "italy": "Italy",
                }
                return canonical.get(country, country.title())
    for country in set(COUNTRIES.values()):
        name = _normalise_country_text(country)
        if name and re.search(r"(?<![a-z0-9])" + re.escape(name) + r"(?![a-z0-9])", normalized):
            return country
    return ""


def classify_country(item):
    """Return country plus explainable confidence; never infer from a stream IP or bypass geo-blocks."""
    group = item.get("group_title") or ""
    country = _country_from_text(group)
    if country:
        return country, "HIGH", "explicit_country_in_group_title"

    tvg_id = (item.get("tvg_id") or "").strip().lower()
    match = re.search(r"(?:^|[.-])([a-z]{2})$", tvg_id)
    suffix = match.group(1) if match else ""
    if suffix in COUNTRIES:
        return COUNTRIES[suffix], "HIGH", "country_code_suffix_in_tvg_id"

    # Country tokens inside tvg-id are accepted only as complete tokens.
    for code in ("bd", "us", "gb", "uk", "de", "ae", "jp", "in", "it"):
        if re.search(r"(?:^|[._-])" + code + r"(?:$|[._-])", tvg_id):
            return COUNTRIES[code], "MEDIUM", "country_code_token_in_tvg_id"

    # An explicitly country-named source path or country-code playlist filename
    # is useful metadata, but weaker than the channel's own EPG metadata.
    source_file = (item.get("source_file") or "").replace("\\\\", "/")
    for part in source_file.lower().split("/"):
        stem = re.sub(r"\.(m3u8?|txt)$", "", part)
        country = _country_from_text(stem)
        if country:
            return country, "MEDIUM", "country_named_source_file"
        code = stem.strip()
        if code in ("bd", "us", "gb", "uk", "de", "ae", "jp", "in", "it"):
            return COUNTRIES[code], "MEDIUM", "country_code_source_file"

    # Carefully curated exact channel identities only; broad brand-name guesses
    # are intentionally excluded because many channels are retransmitted abroad.
    channel = _normalise_country_text(item.get("channel_name") or item.get("tvg_name") or "")
    for known_country, names in COUNTRY_CHANNEL_HINTS.items():
        if channel in {_normalise_country_text(name) for name in names}:
            return known_country, "MEDIUM", "curated_exact_channel_identity"

    return "Unclassified", "LOW", "insufficient_country_metadata"


def identify_country(item):
    return classify_country(item)[0]


def write_country_playlists(candidates):
    """Publish only probe-verified streams into country-specific M3U files."""
    folder = ROOT / "playlists" / "countries"
    folder.mkdir(parents=True, exist_ok=True)
    verified_items = [x for x in candidates if x.get("probe_verified") and x.get("tier") != "DEAD"]
    if not verified_items:
        raise RuntimeError("No probe-verified candidates; preserving previous country playlists")
    grouped = {}
    required_countries = ("Bangladesh", "USA", "UK", "Germany", "UAE", "Japan")
    for country in required_countries:
        grouped.setdefault(country, [])
    for item in candidates:
        if not item.get("probe_verified") or item.get("tier") == "DEAD":
            continue
        country = item.get("country_category") or "Unclassified"
        if item.get("country_confidence") not in ("HIGH", "MEDIUM"):
            country = "Unclassified"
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
            "playlist_status": "READY" if seen_urls else "EMPTY_AWAITING_VERIFIED_SOURCES",
            "verification_note": "Probe-verified from one runner; not proof of access from this country or worldwide.",
        })

    index = [
        "# PlayON Country-wise Passed Playlists", "",
        "Only candidates passing at least 2 of 3 media probes are included.",
        "Country classification uses explainable layers: explicit group-title and tvg-id suffix (HIGH), country tokens in tvg-id or country-named source files or curated exact channel identities (MEDIUM). Weak clues stay Unclassified.",
        "Empty country playlists are created for Bangladesh, USA, UK, Germany, UAE and Japan so their direct endpoints are ready; they are not presented as having passed channels.",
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

    # Never replace a good report or delete generated playlists after a failed
    # repository search. A zero-result run is a discovery failure, not success.
    if not repo_rows:
        print("Discovery aborted: repository search returned zero repositories; previous outputs preserved.")
        raise SystemExit(2)

    for repo in repo_rows[:MAX_REPOSITORIES]:
        if scanned >= MAX_PLAYLIST_FILES - MAX_EXTERNAL_PLAYLIST_FILES:
            break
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
                        normalized = normalize_channel_name(item["channel_name"])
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


    # Supplement GitHub discovery with public catalog adapters. These M3U
    # files still pass through the same parser, dedupe logic and 3x media probe.
    external_playlist_urls, external_metadata_sources = discover_external_catalogs(errors)
    external_scanned = 0
    for playlist_url in external_playlist_urls[:MAX_EXTERNAL_PLAYLIST_FILES]:
        if scanned >= MAX_PLAYLIST_FILES:
            break
        try:
            raw = get(playlist_url, limit=2_000_000)[1].decode("utf-8-sig", "replace")
            scanned += 1
            external_scanned += 1
            parsed_url = urllib.parse.urlsplit(playlist_url)
            source_path = parsed_url.path
            for item in parse_playlist(raw):
                normalized = normalize_channel_name(item["channel_name"])
                key = (item["stream_url"], normalized)
                if key in seen:
                    continue
                seen.add(key)
                candidates.append({
                    **item,
                    "source_repository": "Doubo / streamline-iptv/iptv-playlists",
                    "source_repository_url": "https://doubo.tv/en/playlists/",
                    "source_file": source_path,
                    "source_file_url": playlist_url,
                    "repository_license": "UNKNOWN",
                    "rights_status": "PENDING_REVIEW",
                    "discovery_source_type": "external_catalog",
                })
        except Exception as exc:
            errors.append({
                "source": "external_catalog",
                "playlist": playlist_url,
                "error": type(exc).__name__,
            })

    candidates = candidates[:MAX_CANDIDATES]
    if not candidates:
        print("Discovery aborted: no playlist candidates found; previous reports and country playlists preserved.")
        raise SystemExit(2)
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
            country, confidence, reason = classify_country(item)
            item["country_category"] = country
            item["country_confidence"] = confidence
            item["country_reason"] = reason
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
        "github_and_external_playlist_files_scanned": scanned,
        "external_catalog_playlist_files_scanned": external_scanned,
        "external_catalog_sources": external_metadata_sources,
        "candidates": len(candidates),
        "quality_counts": counts,
        "probe_verified": sum(x["probe_verified"] for x in candidates),
        "global_access_verified": 0,
        "global_access_unverified": len(candidates),
        "country_categories": len(country_categories),
        "country_playlist_channels": sum(x["verified_channels"] for x in country_categories),
        "country_confidence_counts": {
            level: sum(x.get("country_confidence") == level for x in candidates)
            for level in ("HIGH", "MEDIUM", "LOW")
        },
        "country_candidate_counts": {
            country: sum(x.get("country_category") == country for x in candidates)
            for country in ("Bangladesh", "USA", "UK", "Germany", "UAE", "Japan", "India", "Italy", "Unclassified")
        },
        "regional_checks": "NOT_PERFORMED: GitHub-hosted runner is a single network region",
    }
    report = {
        **status,
        "scope": "Worldwide public GitHub and external-catalog M3U discovery",
        "external_catalog_sources": external_metadata_sources,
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
        f"- Playlist files scanned (GitHub + external catalogs): {scanned}",
        f"- External catalog M3U files scanned: {external_scanned}",
        f"- Unique channel/URL candidates: {len(candidates)}",
        f"- Probe verified (at least 2/3): {status['probe_verified']}",
        "- Worldwide access verified: 0 (regional probes not configured)",
        "",
        "## Quality counts",
    ]
    md.extend(f"- {tier}: {counts[tier]}" for tier in tiers)
    md.extend([
        "",
        "## External catalog adapters",
        f"- Doubo M3U playlists discovered: {next((x.get('playlist_urls_discovered', 0) for x in external_metadata_sources if x.get('source', '').startswith('Doubo')), 0)}; scanned: {external_scanned}.",
        "- TVEPG is recorded as EPG metadata only; it is not a source of playable stream URLs. DRM/session examples are excluded.",
        "",
        "## Country-wise passed playlists",
        "Direct M3U links are generated in playlists/countries/ and indexed in playlists/COUNTRY-PLAYLISTS.md.",
        "Country classification uses canonical country names across explicit group-title, tvg-id suffix/token, country-named source files, and curated exact channel identities. Country names are normalized so aliases such as USA/United States, UK/United Kingdom, UAE/United Arab Emirates, and Bangladesh/BDIX cannot create duplicate country playlists.",
        "Weak or ambiguous clues remain Unclassified. Only candidates passing at least 2 of 3 probes are published; country-level regional access is not tested.",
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
            f"- Country classification: {item.get('country_category', 'Unclassified')} / {item.get('country_confidence', 'LOW')} / {item.get('country_reason', 'not_classified')}",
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
