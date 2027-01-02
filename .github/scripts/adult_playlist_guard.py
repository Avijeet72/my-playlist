#!/usr/bin/env python3
"""Metadata-based content safety gate for PlayON playlist publication.

This gate blocks explicit and obfuscated adult-labelled entries before publication.
It does not inspect decoded video frames; streams with misleading/blank metadata
cannot be reliably classified by this script alone.
"""
from __future__ import annotations
import html
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
QUARANTINE = ROOT / "playlists" / "Quarantined-Adult-PlayON.m3u"

# Keep the legitimate mainstream network "Adult Swim" out of the filter.
ADULT_PATTERNS = [
    re.compile(r"\badult(?!\s*swim)\b", re.I),
    re.compile(r"\b(?:xxx|porn(?:ography)?|erotic|nsfw|18\s*\+|18plus|x[- ]?rated)\b", re.I),
    re.compile(r"\b(?:sex(?:ual)?\s*(?:channel|tv|content)|uncensored\s*(?:adult|xxx))\b", re.I),
    re.compile(r"\b(?:hentai|milf|cam\s*(?:girl|boy|show)|webcam\s*sex|live\s*sex|stripper\s*tv)\b", re.I),
    # Explicit sexual acts/body-content labels missed by the earlier narrow filter.
    re.compile(r"\bsex(?:ual)?\s*(?:video|mms|scene|collection|show|clip|scandal)\b", re.I),
    re.compile(r"\bsexy\s+(?:girl|babe|gf|wife|woman|ass|body|figure|indian|bengali|assamese)\b", re.I),
    # Known adult-feed domains and labels are blocked even when an individual title looks innocuous.
    re.compile(r"\b(?:kaamdesi|kamadesi|adultiptv)\b", re.I),
    # Block the explicit BrothelLovers adult channel brand, including spaced variants.
    re.compile(r"\bbroth(?:a|e)\s*lovers\b", re.I),
    re.compile(r"\b(?:blow\s*job|hand\s*job|masturbat\w*|nudity|nude\s*(?:body|show|video)?|boobs?|breasts?|pussy|dick|cum(?:shot)?|fingering|fuck\w*|horny|orgasm\w*|anal\s*(?:sex|play)?|bukkake|threesome|incest|strip(?:ping)?\s*(?:show|video|girl)?|escort\s*(?:service|girl)?)\b", re.I),
    re.compile(r"(?:^|[./_?&=\-])(?:xxx|porn|adult|nsfw|erotic|hentai)(?:[./_?&=\-]|$)", re.I),
]

def parse_entries(text: str):
    header, entries, current = [], [], None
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
    attrs = " ".join(re.findall(r'[\w-]+="[^"]*"', extinf))
    return " ".join([display, extinf, attrs, *entry])

def normalized_label(entry):
    raw = channel_label(entry)
    decoded = html.unescape(unquote(raw))
    normalized = unicodedata.normalize("NFKC", decoded).casefold()
    # Catch common punctuation/spacing obfuscation such as p.o.r.n or x x x.
    compact = re.sub(r"[^a-z0-9]+", "", normalized)
    spaced = re.sub(r"[^a-z0-9]+", " ", normalized)
    return raw + "\n" + decoded + "\n" + spaced + "\n" + compact

def adult_reason(entry):
    text = normalized_label(entry)
    for pattern in ADULT_PATTERNS:
        match = pattern.search(text)
        if match:
            return f"content_safety:{match.group(0)[:48]}"
    # Compact checks catch separators and encoded punctuation without matching
    # the legitimate phrase "Adult Swim".
    compact = re.sub(r"[^a-z0-9]+", "", unicodedata.normalize("NFKC", html.unescape(unquote(channel_label(entry)))).casefold())
    if "adultswim" not in compact and any(token in compact for token in ("porn", "hentai", "nsfw", "xxx", "erotic")):
        return "content_safety:obfuscated_label"
    return ""

def sanitize_playlist_text(text: str):
    header, entries = parse_entries(text)
    safe_entries, quarantined = [], []
    count = 0
    for entry in entries:
        reason = adult_reason(entry)
        if reason:
            count += 1
            extinf = next((line for line in entry if line.lstrip().startswith("#EXTINF")), "#EXTINF:-1,Unknown")
            # Metadata only: never copy stream URLs, credentials or query tokens.
            metadata = [line for line in entry if line.lstrip().startswith("#") and not line.lstrip().startswith("#PLAYON-SOURCE:")]
            quarantined.extend([extinf, f"#QUARANTINED:{reason}", "# Stream URL withheld by publication safety gate"])
            quarantined.extend(line for line in metadata if line != extinf and not line.startswith("#QUARANTINED:"))
        else:
            safe_entries.append(entry)
    safe_text = "\n".join(header + [line for entry in safe_entries for line in entry]) + "\n"
    return safe_text, "\n".join(quarantined), count

def main(paths):
    quarantine_entries, total_removed = [], 0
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
        print(f"CONTENT REVIEW: {raw_path}: quarantined {removed} suspicious/adult-labelled entry(s)")
    QUARANTINE.parent.mkdir(parents=True, exist_ok=True)
    existing = QUARANTINE.read_text(encoding="utf-8") if QUARANTINE.exists() else "#EXTM3U\n# PlayON content-safety quarantine; URLs intentionally withheld\n"
    if quarantine_entries:
        QUARANTINE.write_text(existing.rstrip() + "\n" + "\n".join(quarantine_entries) + "\n", encoding="utf-8", newline="\n")
    elif not QUARANTINE.exists():
        QUARANTINE.write_text(existing, encoding="utf-8", newline="\n")
    print(f"CONTENT REVIEW COMPLETE: {total_removed} suspicious/adult-labelled channel(s) blocked.")
    return total_removed

if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage: adult_playlist_guard.py <generated.m3u> [more playlists...]")
    main(sys.argv[1:])
