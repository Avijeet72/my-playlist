# PlayON All-Servers Multi-Source Analysis

- Generated UTC: 2026-12-24T12:39:44.702544+00:00
- Configured sources: 9
- Source entries: 5506
- Bangladesh/India discovery candidates loaded: 6
- Unique URLs found: 2503
- URLs tested: 2503
- URLs over test cap: 0
- Passed initial HTTP/HLS probe: 2064
- Failed: 155
- Uncertain: 284
- Skipped private/local: 0
- Grouped channels: 1952
- Channels with multiple sources: 102
- Sources retained in grouped output: 2064

## Per-server scan
- **PlayON** (Active-PlayON.m3u): LOADED; entries: 722
- **TV Chit** (Tvchit-active.m3u): LOADED; entries: 583
- **Bypass 3** (Bypass-3-active.m3u): LOADED; entries: 745
- **Neoxinic** (neoxinic-active.m3u): LOADED; entries: 496
- **FreeHunter** (FreeHunter-active.m3u): LOADED; entries: 142
- **Rokonip** (Rokonip-active.m3u): LOADED; entries: 912
- **Bulutindia** (Bulutindia-active.m3u): LOADED; entries: 704
- **AynaOTT** (AynaOTT-active.m3u): LOAD_FAILED; entries: 0
- **Temporary current playlist** (temporay.m3u): LOADED; entries: 1196
- **Bangladesh/India discovery candidates** (reports/alternative-sources-latest.json): LOADED; entries: 6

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
