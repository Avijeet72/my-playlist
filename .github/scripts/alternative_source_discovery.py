#!/usr/bin/env python3
"""Report-only discovery of replacement streams from user-provided GitHub sources."""
import json, os, re, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CATALOG = ROOT / "alternative-source-catalog.json"
PLAYLIST = ROOT / "temporay.m3u"
BACKUPS = ROOT / "backups"
REPORTS = ROOT / "reports"
API = "https://api.github.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
UA = "PlayON-Alternative-Source-Discovery/1.0"
MAX_FILES_PER_REPO, MAX_TOTAL_FILES, MAX_FILE_BYTES, TIMEOUT = 25, 300, 2_000_000, 15
HEADERS = {"User-Agent": UA, "Accept": "application/vnd.github+json",
           **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {})}

def http_get(url, headers=None, limit=MAX_FILE_BYTES):
    req = urllib.request.Request(url, headers={**HEADERS, **(headers or {})})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
        body = response.read(limit + 1)
        if len(body) > limit:
            raise ValueError("response_too_large")
        return response.status, body, dict(response.headers.items())

def api_json(url):
    _, body, _ = http_get(url, limit=20_000_000)
    return json.loads(body.decode("utf-8"))

def repo_from_url(url):
    p = urllib.parse.urlparse(url)
    if p.netloc.lower() not in ("github.com", "www.github.com"):
        return None, None
    bits = [x for x in p.path.split("/") if x]
    if len(bits) < 2 or bits[0].lower() == "topics":
        return None, None
    if bits[1] in ("blob", "tree", "issues", "pulls"):
        return None, None
    return bits[0], bits[1]

def profile_repos(owner):
    repos = []
    for page in (1, 2):
        data = api_json(f"{API}/users/{urllib.parse.quote(owner)}/repos?per_page=100&page={page}&type=public")
        if not isinstance(data, list):
            break
        repos.extend(data)
        if len(data) < 100:
            break
    return repos

def playlist_files(owner, repo, ref_hint=None):
    meta = api_json(f"{API}/repos/{owner}/{repo}")
    branch = ref_hint or meta.get("default_branch") or "main"
    try:
        tree = api_json(f"{API}/repos/{owner}/{repo}/git/trees/{urllib.parse.quote(branch, safe='')}?recursive=1")
    except Exception:
        branch = meta.get("default_branch") or "main"
        tree = api_json(f"{API}/repos/{owner}/{repo}/git/trees/{urllib.parse.quote(branch, safe='')}?recursive=1")
    found = []
    for item in tree.get("tree", []):
        path = item.get("path", "")
        low = path.lower()
        if item.get("type") == "blob" and int(item.get("size") or 0) <= MAX_FILE_BYTES:
            if low.endswith((".m3u", ".m3u8", ".m3u.txt", "playlists.md", "playlist.txt")):
                found.append((path, branch))
    found.sort(key=lambda x: (0 if x[0].lower().endswith((".m3u", ".m3u8")) else 1, x[0].count("/"), x[0]))
    return found[:MAX_FILES_PER_REPO]

def parse_entries(text):
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    groups, pending = [], []
    for line in lines:
        s = line.strip()
        if not s:
            continue
        if s.startswith("#EXTINF"):
            if pending:
                groups.append(pending)
            pending = [line]
        elif pending:
            pending.append(line)
    if pending:
        groups.append(pending)
    result = []
    for group in groups:
        ext = next((x for x in group if x.strip().startswith("#EXTINF")), "")
        url = next((x.strip() for x in reversed(group) if x.strip() and not x.strip().startswith("#") and x.strip().lower().startswith(("http://", "https://"))), "")
        if not url:
            continue
        name = ext.rsplit(",", 1)[-1].strip() if "," in ext else ""
        attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', ext))
        result.append({"name": name, "tvg_id": attrs.get("tvg-id", ""), "url": url})
    return result

def norm(value):
    return re.sub(r"[^a-z0-9]+", "", (value or "").casefold())

def target_channels():
    if not PLAYLIST.is_file():
        return [], "temporay.m3u was not found"
    active_entries = parse_entries(PLAYLIST.read_text(encoding="utf-8-sig", errors="replace"))
    active_urls = {e["url"] for e in active_entries}
    backups = sorted(BACKUPS.glob("temporay-*.m3u"), key=lambda p: p.stat().st_mtime, reverse=True)
    missing, seen = [], set()
    if backups:
        old = parse_entries(backups[0].read_text(encoding="utf-8-sig", errors="replace"))
        for entry in old:
            if entry["url"] not in active_urls:
                key = (norm(entry["tvg_id"]), norm(entry["name"]))
                if key not in seen:
                    seen.add(key)
                    missing.append(entry)
        comparison_note = f"Compared {backups[0].name} against current temporay.m3u"
    else:
        comparison_note = "No historical backup; using current playlist as discovery targets."
    # If no removed channels are identified, search alternatives for current channels too.
    if not missing:
        for entry in active_entries:
            key = (norm(entry["tvg_id"]), norm(entry["name"]))
            if key not in seen:
                seen.add(key)
                missing.append(entry)
        comparison_note += " No removed channels found, so all current channels are used as targets."
    return missing, comparison_note

def probe(url):
    try:
        status, body, _ = http_get(url, {"Range": "bytes=0-65535", "Accept": "*/*"}, 131072)
        if not 200 <= status < 300 or not body:
            return False, f"http_{status}_or_empty"
        if body.lstrip().startswith(b"#EXTM3U"):
            text = body.decode("utf-8", errors="replace")
            child = next((x.strip() for x in text.splitlines() if x.strip() and not x.lstrip().startswith("#")), "")
            if not child:
                return False, "hls_manifest_has_no_child"
            child_url = urllib.parse.urljoin(url, child)
            cstatus, cbody, _ = http_get(child_url, {"Range": "bytes=0-65535", "Accept": "*/*"}, 131072)
            if not 200 <= cstatus < 300 or not cbody:
                return False, f"hls_child_http_{cstatus}_or_empty"
            if cbody.lstrip().startswith(b"#EXTM3U"):
                child_text = cbody.decode("utf-8", errors="replace")
                segment = next((x.strip() for x in child_text.splitlines() if x.strip() and not x.lstrip().startswith("#")), "")
                if segment:
                    surl = urllib.parse.urljoin(child_url, segment)
                    sstatus, sbody, _ = http_get(surl, {"Range": "bytes=0-65535", "Accept": "*/*"}, 131072)
                    if not 200 <= sstatus < 300 or not sbody:
                        return False, f"hls_segment_http_{sstatus}_or_empty"
            return True, "manifest_and_child_responded"
        return True, f"http_{status}_nonempty_response"
    except urllib.error.HTTPError as exc:
        return False, f"http_{exc.code}"
    except Exception as exc:
        return False, type(exc).__name__


DISCOVERY_QUERIES = {
    "Bangladesh": ["iptv Bangladesh", "BDIX IPTV", "Bangla TV playlist"],
    "India": ["iptv India", "Indian IPTV playlist", "India M3U TV"]
}
MAX_DISCOVERED_REPOS = 60

def discover_repositories():
    """Find recent public repository candidates; discovery is metadata-only until scanned."""
    found = {}
    for country, queries in DISCOVERY_QUERIES.items():
        for query in queries:
            try:
                q = urllib.parse.quote(query + " fork:false")
                data = api_json(f"{API}/search/repositories?q={q}&sort=updated&order=desc&per_page=30")
                for repo in data.get("items", []):
                    if repo.get("archived") or not repo.get("full_name"):
                        continue
                    key = repo["full_name"].casefold()
                    item = found.setdefault(key, {
                        "repository": repo["full_name"],
                        "url": repo.get("html_url", ""),
                        "description": (repo.get("description") or "")[:300],
                        "last_updated": repo.get("updated_at", ""),
                        "stars": repo.get("stargazers_count", 0),
                        "countries": [],
                        "matched_queries": []
                    })
                    if country not in item["countries"]:
                        item["countries"].append(country)
                    if query not in item["matched_queries"]:
                        item["matched_queries"].append(query)
            except Exception as exc:
                # Search endpoint may be rate-limited; keep the rest of the scan running.
                continue
    items = sorted(found.values(), key=lambda x: (x["last_updated"], x["stars"]), reverse=True)
    return items[:MAX_DISCOVERED_REPOS]

def main():
    REPORTS.mkdir(exist_ok=True)
    config = json.loads(CATALOG.read_text(encoding="utf-8"))
    missing, target_note = target_channels()
    specs, skipped, errors = {}, [], []
    discovered_repositories = discover_repositories()
    profile_sources = []
    # Prioritize explicitly supplied repositories, then newly discovered country leads.
    for source in config.get("sources", []):
        url = source.get("url", "")
        owner, repo = repo_from_url(url)
        if owner and repo:
            parts = [x for x in urllib.parse.urlparse(url).path.split("/") if x]
            ref = parts[3] if len(parts) >= 4 and parts[2] in ("tree", "blob") else None
            specs[(owner, repo)] = ref
        elif source.get("type") == "profile":
            profile_sources.append((url, urllib.parse.urlparse(url).path.strip("/").split("/")[0]))
        else:
            skipped.append({"source": url, "reason": "website_or_topic_requires_manual_playlist_endpoint_review"})
    for item in discovered_repositories:
        owner_repo = item["repository"].split("/", 1)
        if len(owner_repo) == 2:
            specs.setdefault((owner_repo[0], owner_repo[1]), None)
    # Profile repositories are lower priority so they do not crowd out country discoveries.
    for source_url, owner in profile_sources:
        if owner:
            try:
                for item in profile_repos(owner):
                    specs.setdefault((owner, item["name"]), None)
            except Exception as exc:
                errors.append({"source": source_url, "reason": type(exc).__name__})

    candidates, files_scanned = [], 0
    for (owner, repo), ref in list(specs.items())[:150]:
        try:
            for path, branch in playlist_files(owner, repo, ref):
                if files_scanned >= MAX_TOTAL_FILES:
                    break
                raw_url = "https://raw.githubusercontent.com/" + owner + "/" + repo + "/" + urllib.parse.quote(branch, safe="") + "/" + urllib.parse.quote(path, safe="/")
                try:
                    _, body, _ = http_get(raw_url)
                    entries = parse_entries(body.decode("utf-8-sig", errors="replace"))
                    files_scanned += 1
                    for target in missing:
                        tid, tname = norm(target["tvg_id"]), norm(target["name"])
                        for entry in entries:
                            if (tid and norm(entry["tvg_id"]) == tid) or (tname and norm(entry["name"]) == tname):
                                candidates.append({
                                    "channel": target["name"], "candidate_channel": entry["name"],
                                    "candidate_tvg_id": entry["tvg_id"], "stream_url": entry["url"],
                                    "source_repository": f"{owner}/{repo}", "source_file": path,
                                    "source_file_url": f"https://github.com/{owner}/{repo}/blob/{branch}/{path}"
                                })
                except Exception as exc:
                    errors.append({"repository": f"{owner}/{repo}", "file": path, "reason": type(exc).__name__})
            if files_scanned >= MAX_TOTAL_FILES:
                break
        except Exception as exc:
            errors.append({"repository": f"{owner}/{repo}", "reason": type(exc).__name__})

    unique = {}
    for item in candidates:
        unique.setdefault((norm(item["channel"]), item["stream_url"]), item)
    candidates = list(unique.values())[:150]
    for item in candidates:
        ok, reason = probe(item["stream_url"])
        item["probe_passed"] = ok
        item["probe_result"] = reason
        item["approval_status"] = "PENDING_MANUAL_REVIEW" if ok else "DO_NOT_APPROVE"
        time.sleep(0.05)

    now = datetime.now(timezone.utc).isoformat()
    report = {
        "generated_at_utc": now, "target_note": target_note,
        "discovery_scope": ["Bangladesh", "India"],
        "discovery_method": "GitHub public repository search sorted by most recently updated; results are leads, not verified or endorsed sources.",
        "missing_channels_detected": len(missing), "repositories_discovered": len(specs),
        "new_repository_discoveries": len(discovered_repositories),
        "discovered_repositories": discovered_repositories,
        "playlist_files_scanned": files_scanned, "candidate_count": len(candidates),
        "probe_passed_count": sum(1 for x in candidates if x["probe_passed"]),
        "candidates": candidates, "skipped_sources": skipped, "scan_errors": errors[:100],
        "important": "A successful HTTP/HLS probe does not guarantee full playback, regional access, or redistribution rights. Report only; no playlist is modified."
    }
    (REPORTS / "alternative-sources-latest.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md = ["# PlayON Alternative Source Discovery Report", "", f"- Generated: {now}",
          f"- Target channels detected: {len(missing)}", f"- Repositories discovered: {len(specs)}",
          f"- Playlist files scanned: {files_scanned}", f"- Candidate URLs: {len(candidates)}",
          f"- Passed initial HTTP/HLS probe: {report['probe_passed_count']}", "",
          f"Target identification: {target_note}", "",
          "> Probe success is not a guarantee of full playback or authorization. Manual review is required. Nothing is pushed automatically.", ""]
    if not missing:
        md += ["## No target channels identified", "A backup created by the existing checker is required to compare removed entries with the current playlist.", ""]
    if discovered_repositories:
        md += ["## Newly discovered Bangladesh / India repositories",
               "These are repository leads, not verified stream sources. Check the repository's license, update workflow, and stream permissions before use.", ""]
        for d in discovered_repositories:
            md += [f"### {d['repository']}", f"- Countries matched: {', '.join(d['countries'])}",
                   f"- Last repository update: {d['last_updated'] or 'unknown'}",
                   f"- Stars: {d['stars']}", f"- Description: {d['description'] or 'none'}",
                   f"- Repository: {d['url']}", ""]
    if candidates:
        for c in candidates:
            md += [f"## {c['channel'] or 'Unknown channel'}", f"- Candidate channel: {c['candidate_channel']}",
                   f"- Repository: {c['source_repository']}", f"- Playlist file: {c['source_file_url']}",
                   f"- Stream URL: {c['stream_url']}", f"- Probe: {'PASSED' if c['probe_passed'] else 'FAILED'} ({c['probe_result']})",
                   f"- Approval: {c['approval_status']}", ""]
    else:
        md += ["## Candidates", "No exact channel matches found in the scanned playlists.", ""]
    if skipped:
        md += ["## Sources requiring manual endpoint review"] + [f"- {x['source']}: {x['reason']}" for x in skipped] + [""]
    if errors:
        md += ["## Scan errors"] + [f"- {x}" for x in errors[:50]] + [""]
    (REPORTS / "alternative-sources-latest.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"Discovery complete: {len(discovered_repositories)} new Bangladesh/India repository leads; {len(missing)} target channels; {files_scanned} playlist files; {len(candidates)} stream candidates; {report['probe_passed_count']} passed probe.")

if __name__ == "__main__":
    main()
