# PlayON All-Servers Multi-Source Analysis

- Generated UTC: 2026-12-23T11:02:41.203216+00:00
- Configured sources: 8
- Source entries: 5589
- Bangladesh/India discovery candidates loaded: 1
- Unique URLs found: 2508
- URLs tested: 2508
- URLs over test cap: 0
- Passed initial HTTP/HLS probe: 2099
- Failed: 183
- Uncertain: 226
- Skipped private/local: 0
- Grouped channels: 1984
- Channels with multiple sources: 105
- Sources retained in grouped output: 2099

## Per-server scan
- **PlayON** (Active-PlayON.m3u): LOADED; entries: 744
- **TV Chit** (Tvchit-active.m3u): LOADED; entries: 580
- **Bypass 3** (Bypass-3-active.m3u): LOADED; entries: 753
- **Neoxinic** (neoxinic-active.m3u): LOADED; entries: 502
- **FreeHunter** (FreeHunter-active.m3u): LOADED; entries: 139
- **Rokonip** (Rokonip-active.m3u): LOADED; entries: 918
- **Bulutindia** (Bulutindia-active.m3u): LOADED; entries: 706
- **Temporary current playlist** (temporay.m3u): LOADED; entries: 1246
- **Bangladesh/India discovery candidates** (reports/alternative-sources-latest.json): LOADED; entries: 1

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
