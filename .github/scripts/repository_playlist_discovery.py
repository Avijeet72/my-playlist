#!/usr/bin/env python3
"""Discover every M3U/M3U8 playlist in configured GitHub repositories.

The manifest is regenerated on every hourly run. New upstream playlist files are
therefore added automatically without editing playon-sources.json.
"""
import hashlib
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "playon-sources.json"
MANIFEST = ROOT / "discovered-playlist-feeds.json"
API = "https://api.github.com"
HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
    "User-Agent": "PlayON-Repository-Auto-Discovery/1.0",
}
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"
MAX_PLAYLISTS_PER_REPO = 10000
MAX_FILE_BYTES = 64 * 1024 * 1024


def api_json(url):
    request = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def safe_stem(value):
    value = re.sub(r"[^A-Za-z0-9_-]+", "-", value).strip("-_")
    return value[:52] or "playlist"


def repository_specs(config):
    specs = {}
    for item in config.get("repository_sources", []):
        owner, repo = item.get("owner"), item.get("repo")
        if owner and repo:
            specs[(owner.casefold(), repo.casefold())] = {
                "owner": owner, "repo": repo,
                "branch": item.get("branch", ""),
                "name": item.get("name") or f"{owner}/{repo}",
            }

    # Backward-compatible discovery: infer repositories from every configured
    # raw.githubusercontent.com feed, so existing source entries are covered.
    for item in config.get("playlists", []):
        match = re.match(
            r"https?://raw\.githubusercontent\.com/([^/]+)/([^/]+)/([^/]+)/(.+)$",
            item.get("source_url", ""), re.I
        )
        if match:
            owner, repo, branch, _ = match.groups()
            if owner.casefold() == "avijeet72" and repo.casefold() == "my-playlist":
                continue
            key = (owner.casefold(), repo.casefold())
            specs.setdefault(key, {
                "owner": owner, "repo": repo, "branch": branch,
                "name": f"{owner}/{repo}",
            })
    return list(specs.values())


def discover(spec, configured_urls):
    owner, repo = spec["owner"], spec["repo"]
    repo_data = api_json(f"{API}/repos/{owner}/{repo}")
    branch = spec.get("branch") or repo_data.get("default_branch") or "main"
    # A configured raw feed may be pinned to a commit for reproducibility.
    # Discovery follows the repository's default branch so future new files
    # are still found automatically.
    if re.fullmatch(r"[0-9a-fA-F]{40}", branch):
        branch = repo_data.get("default_branch") or "main"
    encoded_branch = urllib.parse.quote(branch, safe="")
    tree = api_json(
        f"{API}/repos/{owner}/{repo}/git/trees/{encoded_branch}?recursive=1"
    )
    if tree.get("truncated"):
        raise RuntimeError(f"Git tree truncated for {owner}/{repo}; refusing partial discovery")
    files = []
    for node in tree.get("tree", []):
        path = node.get("path", "")
        lower = path.casefold()
        if node.get("type") != "blob" or not lower.endswith((".m3u", ".m3u8")):
            continue
        # Exclude adult-labelled upstream playlist files before creating feeds.
        path_tokens = re.sub(r"[^a-z0-9]+", " ", lower).split()
        blocked_tokens = {"adult", "xxx", "porn", "pornography", "nsfw", "erotic", "hentai", "18plus"}
        if blocked_tokens.intersection(path_tokens):
            print(f"EXCLUDED ADULT-LABELLED UPSTREAM PLAYLIST: {owner}/{repo}/{path}")
            continue
        size = int(node.get("size") or 0)
        if size > MAX_FILE_BYTES:
            raise RuntimeError(
                f"{owner}/{repo}/{path} is {size} bytes (limit {MAX_FILE_BYTES}); "
                "refusing to silently omit a playlist."
            )
        files.append((path, size))
    files.sort(key=lambda pair: pair[0].casefold())
    if len(files) > MAX_PLAYLISTS_PER_REPO:
        raise RuntimeError(
            f"{owner}/{repo} exposes {len(files)} playlists (limit {MAX_PLAYLISTS_PER_REPO}); "
            "refusing silent partial coverage"
        )

    feeds = []
    extra_files = [
        (path, size) for path, size in files
        if f"https://raw.githubusercontent.com/{owner}/{repo}/"
           f"{urllib.parse.quote(branch, safe='')}/{urllib.parse.quote(path, safe='/')}"
           not in configured_urls
    ]
    if extra_files:
        playlist_urls = [
            f"https://raw.githubusercontent.com/{owner}/{repo}/"
            f"{urllib.parse.quote(branch, safe='')}/{urllib.parse.quote(path, safe='/')}"
            for path, _ in extra_files
        ]
        digest = hashlib.sha1(f"{owner}/{repo}".encode()).hexdigest()[:10]
        stem = safe_stem(f"{owner}-{repo}-{digest}")
        feeds.append({
            "name": spec["name"],
            "source_url": playlist_urls[0],
            "source_urls": playlist_urls,
            "upstream_paths": [path for path, _ in extra_files],
            "output_file": f"repo-{stem}-active.m3u",
            "unverified_file": f"repo-{stem}-Unverified.m3u",
            "report_file": f"repo-{stem}-report.json",
            "validation_mode": "three_pass",
            "exclude_drm": True,
            # Discovered feeds use the same hourly checkpoint cadence as configured
            # feeds, allowing later runs to resume without rescanning completed feeds.
            "upstream_refresh": "hourly",
            "enabled": True,
            "repository_discovery": True,
        })
    return branch, feeds


def main():
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    specs = repository_specs(config)
    configured_urls = {item.get("source_url") for item in config.get("playlists", [])}
    all_feeds, report, failures = [], [], []
    for spec in specs:
        try:
            branch, feeds = discover(spec, configured_urls)
            # Keep existing explicitly configured feeds as-is; discover every
            # additional playlist path in the same repository.
            feeds = [feed for feed in feeds if feed["source_url"] not in configured_urls]
            all_feeds.extend(feeds)
            report.append({
                "repository": f"{spec['owner']}/{spec['repo']}",
                "branch": branch, "status": "DISCOVERED",
                "playlist_count": sum(len(feed.get("upstream_paths", [])) for feed in feeds),
                "files": [path for feed in feeds for path in feed.get("upstream_paths", [])],
            })
            file_count = sum(len(feed.get("upstream_paths", [])) for feed in feeds)
            print(f"DISCOVERED {spec['owner']}/{spec['repo']}@{branch}: {file_count} playlist files in {len(feeds)} repository feed(s)")
        except Exception as exc:
            failures.append(f"{spec['owner']}/{spec['repo']}: {type(exc).__name__}: {exc}")
            report.append({
                "repository": f"{spec['owner']}/{spec['repo']}",
                "status": "FAILED", "error": f"{type(exc).__name__}: {exc}",
            })
            print(f"ERROR {spec['owner']}/{spec['repo']}: {exc}")

    # Fail closed if any repository cannot be inspected: do not replace a
    # previously complete manifest with a partial discovery result.
    if failures:
        raise RuntimeError("Repository discovery incomplete; previous manifest preserved:\n" + "\n".join(failures))

    manifest = {
        "schema_version": 1,
        "discovery_mode": "all recursive .m3u and .m3u8 files",
        "generated_by": "repository_playlist_discovery.py",
        "repository_count": len(specs),
        "discovered_playlist_count": sum(len(feed.get("upstream_paths", [])) for feed in all_feeds),
        "repositories": report,
        "playlists": all_feeds,
    }
    temporary = MANIFEST.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(MANIFEST)
    print(f"Published discovery manifest: {len(specs)} repositories, {manifest['discovered_playlist_count']} playlist files in {len(all_feeds)} grouped feeds")


if __name__ == "__main__":
    main()
