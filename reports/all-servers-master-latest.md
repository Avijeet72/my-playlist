# PlayON All-Servers Multi-Source Analysis

- Generated UTC: 2026-12-25T09:46:23.173489+00:00
- Configured sources: 9
- Source entries: 5623
- Bangladesh/India discovery candidates loaded: 35
- Unique URLs found: 2562
- URLs tested: 2562
- URLs over test cap: 0
- Passed initial HTTP/HLS probe: 2153
- Failed: 186
- Uncertain: 223
- Skipped private/local: 0
- Grouped channels: 2012
- Channels with multiple sources: 122
- Sources retained in grouped output: 2153

## Per-server scan
- **PlayON** (Active-PlayON.m3u): LOADED; entries: 697
- **TV Chit** (Tvchit-active.m3u): LOADED; entries: 580
- **Bypass 3** (Bypass-3-active.m3u): LOADED; entries: 747
- **Neoxinic** (neoxinic-active.m3u): LOADED; entries: 499
- **FreeHunter** (FreeHunter-active.m3u): LOADED; entries: 140
- **Rokonip** (Rokonip-active.m3u): LOADED; entries: 912
- **Bulutindia** (Bulutindia-active.m3u): LOADED; entries: 700
- **AynaOTT** (AynaOTT-active.m3u): LOADED; entries: 125
- **Temporary current playlist** (temporay.m3u): LOADED; entries: 1188
- **Bangladesh/India discovery candidates** (reports/alternative-sources-latest.json): LOADED; entries: 35

## Output files
- master-all-servers-playon.m3u: one EXTINF per channel plus multiple PLAYON-SOURCE directives; requires PlayON parser support.
- master-all-servers-grouped.json: grouped JSON manifest with source arrays and server labels.
- master-all-servers-candidates.m3u: standard M3U compatibility file; alternate sources are separate entries.

## Limitations
- Exact normalized name matching only; HD/SD and regional suffixes are preserved; fuzzy matches are not merged.
- Source priority follows configured server order; HTTP probe latency does not measure video startup speed.
- Probe success does not guarantee playback, region availability, or sub-3-second startup.
- Private/BDIX/local addresses are skipped, not labelled dead.
- All sources remain candidates pending manual playback and permission review.
- No source playlist or active temporay.m3u is modified.
