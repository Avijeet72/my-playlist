# PlayON All-Servers Multi-Source Analysis

- Generated UTC: 2026-12-25T03:00:08.080291+00:00
- Configured sources: 9
- Source entries: 5624
- Bangladesh/India discovery candidates loaded: 30
- Unique URLs found: 2558
- URLs tested: 2558
- URLs over test cap: 0
- Passed initial HTTP/HLS probe: 2160
- Failed: 172
- Uncertain: 226
- Skipped private/local: 0
- Grouped channels: 2013
- Channels with multiple sources: 124
- Sources retained in grouped output: 2160

## Per-server scan
- **PlayON** (Active-PlayON.m3u): LOADED; entries: 700
- **TV Chit** (Tvchit-active.m3u): LOADED; entries: 581
- **Bypass 3** (Bypass-3-active.m3u): LOADED; entries: 744
- **Neoxinic** (neoxinic-active.m3u): LOADED; entries: 500
- **FreeHunter** (FreeHunter-active.m3u): LOADED; entries: 141
- **Rokonip** (Rokonip-active.m3u): LOADED; entries: 907
- **Bulutindia** (Bulutindia-active.m3u): LOADED; entries: 703
- **AynaOTT** (AynaOTT-active.m3u): LOADED; entries: 130
- **Temporary current playlist** (temporay.m3u): LOADED; entries: 1188
- **Bangladesh/India discovery candidates** (reports/alternative-sources-latest.json): LOADED; entries: 30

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
