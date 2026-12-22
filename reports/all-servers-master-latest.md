# PlayON All-Servers Multi-Source Analysis

- Generated UTC: 2026-12-22T22:35:53.303730+00:00
- Configured sources: 8
- Source entries: 5599
- Bangladesh/India discovery candidates loaded: 0
- Unique URLs found: 2497
- URLs tested: 2497
- URLs over test cap: 0
- Passed initial HTTP/HLS probe: 2109
- Failed: 156
- Uncertain: 232
- Skipped private/local: 0
- Grouped channels: 1993
- Channels with multiple sources: 106
- Sources retained in grouped output: 2109

## Per-server scan
- **PlayON** (Active-PlayON.m3u): LOADED; entries: 753
- **TV Chit** (Tvchit-active.m3u): LOADED; entries: 579
- **Bypass 3** (Bypass-3-active.m3u): LOADED; entries: 751
- **Neoxinic** (neoxinic-active.m3u): LOADED; entries: 494
- **FreeHunter** (FreeHunter-active.m3u): LOADED; entries: 136
- **Rokonip** (Rokonip-active.m3u): LOADED; entries: 916
- **Bulutindia** (Bulutindia-active.m3u): LOADED; entries: 709
- **Temporary current playlist** (temporay.m3u): LOADED; entries: 1261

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
