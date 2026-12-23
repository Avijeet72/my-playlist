#!/usr/bin/env python3
"""Create a safe manual-review report for unclassified BD/IN playlist entries.

This report never assigns a country and intentionally omits full stream URLs.
"""
import json
import re
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_bd_in_fresh_playlist import identify_country, load_sources, normalize_name

ROOT = Path(__file__).resolve().parents[2]
JSON_OUT = ROOT / "reports" / "bd-in-unclassified-audit-latest.json"
MD_OUT = ROOT / "reports" / "bd-in-unclassified-audit-latest.md"


def review_hints(row):
    hints = []
    group = (row.get("group") or "").casefold()
    if re.search(r"\b(bangladesh|bangladeshi|bd)\\b", group):
        hints.append("group-title mentions Bangladesh/BD")
    if re.search(r"\b(india|indian)\\b", group):
        hints.append("group-title mentions India/Indian")
    host = (urllib.parse.urlparse(row.get("url", "")).hostname or "").casefold()
    if host.endswith(".bd"):
        hints.append("stream hostname uses .bd domain")
    elif host.endswith(".in"):
        hints.append("stream hostname uses .in domain")
    return hints, host


def audit(rows):
    grouped = {}
    for row in rows:
        key = normalize_name(row.get("tvg_name") or row.get("name", "")) or "unknown"
        group = row.get("group") or "Uncategorized"
        hints, host = review_hints(row)
        item = grouped.setdefault(key, {
            "name": row.get("tvg_name") or row.get("name") or "Unknown",
            "entry_count": 0, "groups": {}, "servers": set(), "tvg_ids": set(),
            "languages": set(), "hosts": set(), "review_hints": set()
        })
        item["entry_count"] += 1
        item["groups"][group] = item["groups"].get(group, 0) + 1
        item["servers"].add(row.get("server", "Unknown"))
        if row.get("tvg_id"):
            item["tvg_ids"].add(row["tvg_id"])
        if row.get("language"):
            item["languages"].add(row["language"])
        if host:
            item["hosts"].add(host)
        item["review_hints"].update(hints)

    def ordered(values):
        return sorted(values, key=str.casefold)

    all_names = []
    review_candidates = []
    for item in grouped.values():
        record = {
            "name": item["name"], "entry_count": item["entry_count"],
            "groups": item["groups"], "servers": ordered(item["servers"]),
            "tvg_ids": ordered(item["tvg_ids"]), "languages": ordered(item["languages"]),
            "hosts": ordered(item["hosts"]), "review_hints": ordered(item["review_hints"])
        }
        all_names.append(record)
        if item["review_hints"]:
            review_candidates.append(record)
    sort_key = lambda x: (-x["entry_count"], x["name"].casefold())
    all_names.sort(key=sort_key)
    review_candidates.sort(key=sort_key)
    return {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "unclassified_entry_count": len(rows),
        "unique_normalized_names": len(all_names),
        "review_candidates_with_country_clues": len(review_candidates),
        "country_assignment_policy": "Review hints only. No country is assigned from group-title or hostname clues.",
        "review_candidates": review_candidates,
        "all_unclassified_names": all_names
    }


def main():
    raw, _ = load_sources()
    unclassified = [row for row in raw if not identify_country(row)]
    result = audit(unclassified)
    JSON_OUT.parent.mkdir(parents=True, exist_ok=True)
    JSON_OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Bangladesh + India Unclassified Entry Audit", "",
        f"- Generated UTC: {result['generated_at_utc']}",
        f"- Unclassified entries: {result['unclassified_entry_count']}",
        f"- Unique normalized channel names: {result['unique_normalized_names']}",
        f"- Names with review-only country clues: {result['review_candidates_with_country_clues']}",
        "", "## Review candidates (not automatically classified)",
        "These clues only help manual review; they do not establish country."
    ]
    for item in result["review_candidates"][:250]:
        groups = ", ".join(item["groups"].keys()) or "None"
        clues = "; ".join(item["review_hints"])
        lines.append(f"- **{item['name']}** — {item['entry_count']} entries; groups: {groups}; clues: {clues}")
    lines += [
        "", "## Policy",
        "- No country is assigned from group-title or stream hostname clues alone.",
        "- Bengali/Bangla language is not enough to distinguish Bangladesh from India.",
        "- Full stream URLs and query tokens are omitted from this report.",
        "- Verify broadcaster identity before adding a curated country alias.", ""
    ]
    MD_OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Audited {len(unclassified)} unclassified entries across {len(result['all_unclassified_names'])} normalized names; {len(result['review_candidates'])} names have review-only clues.")


if __name__ == "__main__":
    main()
