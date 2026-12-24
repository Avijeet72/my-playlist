# PlayON All-Servers Multi-Source Analysis

- Generated UTC: 2026-12-24T23:20:41.774847+00:00
- Configured sources: 9
- Source entries: 5593
- Bangladesh/India discovery candidates loaded: 0
- Unique URLs found: 2535
- URLs tested: 2535
- URLs over test cap: 0
- Passed initial HTTP/HLS probe: 2145
- Failed: 159
- Uncertain: 231
- Skipped private/local: 0
- Grouped channels: 2014
- Channels with multiple sources: 115
- Sources retained in grouped output: 2145

## Per-server scan
- **PlayON** (Active-PlayON.m3u): LOADED; entries: 701
- **TV Chit** (Tvchit-active.m3u): LOADED; entries: 576
- **Bypass 3** (Bypass-3-active.m3u): LOADED; entries: 743
- **Neoxinic** (neoxinic-active.m3u): LOADED; entries: 498
- **FreeHunter** (FreeHunter-active.m3u): LOADED; entries: 139
- **Rokonip** (Rokonip-active.m3u): LOADED; entries: 909
- **Bulutindia** (Bulutindia-active.m3u): LOADED; entries: 704
- **AynaOTT** (AynaOTT-active.m3u): LOADED; entries: 134
- **Temporary current playlist** (temporay.m3u): LOADED; entries: 1189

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
