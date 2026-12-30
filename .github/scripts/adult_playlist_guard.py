#!/usr/bin/env python3
"""Final publication gate: remove explicitly adult-labelled M3U entries before publish."""
from __future__ import annotations
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
QUARANTINE = ROOT / "playlists" / "Quarantined-Adult-PlayON.m3u"

# Deliberately avoid matching the legitimate mainstream network "Adult Swim".
ADULT_PATTERNS = [
    re.compile(r"\badult(?!\s*swim)\b", re.I),
    re.compile(r"\b(?:xxx|porn(?:ography)?|erotic|nsfw|18\s*\+|18plus|x[- ]?rated)\b", re.I),
    re.compile(r"\b(?:sex(?:ual)?\s*(?:channel|tv|content)|uncensored\s*(?:adult|xxx))\b", re.I),
    re.compile(r"(?:^|[./_?&=-])(?:xxx|porn|adult|nsfw|erotic)(?:[./_?&=-]|$)", re.I),
]

def parse_entries(text: str):
    header = []
    entries = []
    current = None
    for raw in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        line = raw.rstrip()
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("#EXTM3U"):
            header.append(line)
        elif stripped.startswith("#EXTINF"):
            if current is not None:
                entries.append(current)
            current = [line]
        elif current is not None:
            current.append(line)
        elif stripped.startswith("#"):
            header.append(line)
    if current is not None:
        entries.append(current)
    return header or ["#EXTM3U"], entries

def channel_label(entry):
    extinf = next((line for line in entry if line.lstrip().startswith("#EXTINF")), "")
    display = extinf.rsplit(",", 1)[-1] if "," in extinf else ""
    attrs = " ".join(re.findall(r'[\\w-]+="[^"]*"', extinf))
    return " ".join([display, extinf, attrs, *entry])

def adult_reason(entry):
    text = channel_label(entry)
    for pattern in ADULT_PATTERNS:
        match = pattern.search(text)
        if match:
            return f"adult_label:{match.group(0)}"
    return ""

def sanitize_playlist_text(text: str):
    header, entries = parse_entries(text)
    safe_entries, quarantined = [], []
    quarantine_count = 0
    for entry in entries:
        reason = adult_reason(entry)
        if reason:
            quarantine_count += 1
            extinf = next((line for line in entry if line.lstrip().startswith("#EXTINF")), "#EXTINF:-1,Unknown")
            # Keep identifying metadata only. Never copy stream URLs, credentials or tokens.
            metadata = [line for line in entry if line.lstrip().startswith("#") and not line.lstrip().startswith("#PLAYON-SOURCE:")]
            quarantined.extend([extinf, f"#QUARANTINED:{reason}", "# Stream URL withheld by publication safety gate"])
            for line in metadata:
                if line != extinf and not line.startswith("#QUARANTINED:"):
                    quarantined.append(line)
        else:
            safe_entries.append(entry)
    safe_text = "\n".join(header + [line for entry in safe_entries for line in entry]) + "\n"
    quarantine_text = "\n".join(quarantined)
    return safe_text, quarantine_text, quarantine_count

def main(paths):
    quarantine_entries = []
    total_removed = 0
    for raw_path in paths:
        path = (ROOT / raw_path).resolve()
        if ROOT not in path.parents or path.suffix.lower() not in (".m3u", ".m3u8"):
            raise SystemExit(f"Refusing unsafe playlist path: {raw_path}")
        if not path.is_file():
            raise SystemExit(f"Generated playlist missing: {raw_path}")
        original = path.read_text(encoding="utf-8-sig", errors="replace")
        safe_text, quarantine_text, removed = sanitize_playlist_text(original)
        if removed:
            path.write_text(safe_text, encoding="utf-8", newline="\n")
            quarantine_entries.append(f"# Source file: {raw_path}\n{quarantine_text}")
            total_removed += removed
        print(f"ADULT GUARD: {raw_path}: quarantined {removed} entry(s)")
    QUARANTINE.parent.mkdir(parents=True, exist_ok=True)
    existing = QUARANTINE.read_text(encoding="utf-8") if QUARANTINE.exists() else "#EXTM3U\n# PlayON adult-labelled quarantine; URLs intentionally withheld\n"
    if quarantine_entries:
        QUARANTINE.write_text(existing.rstrip() + "\n" + "\n".join(quarantine_entries) + "\n", encoding="utf-8", newline="\n")
    elif not QUARANTINE.exists():
        QUARANTINE.write_text(existing, encoding="utf-8", newline="\n")
    print(f"ADULT GUARD COMPLETE: {total_removed} adult-labelled channel(s) removed from generated playlists.")
    return total_removed

if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage: adult_playlist_guard.py <generated.m3u> [more playlists...]")
    main(sys.argv[1:])
