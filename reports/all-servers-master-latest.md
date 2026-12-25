# PlayON All-Servers Multi-Source Analysis

- Generated UTC: 2026-12-25T20:13:52.561471+00:00
- Configured sources: 17
- Source entries: 245
- Bangladesh/India discovery candidates loaded: 245
- Unique URLs found: 231
- URLs tested: 231
- URLs over test cap: 0
- Passed initial HTTP/HLS probe: 224
- Failed: 3
- Uncertain: 4
- Skipped private/local: 0
- Grouped channels: 112
- Channels with multiple sources: 60
- Sources retained in grouped output: 224

## Per-server scan
- **PlayON** (Active-PlayON.m3u): LOAD_FAILED; entries: 0
- **TV Chit** (Tvchit-active.m3u): LOAD_FAILED; entries: 0
- **Bypass 3** (Bypass-3-active.m3u): LOAD_FAILED; entries: 0
- **Neoxinic** (neoxinic-active.m3u): LOAD_FAILED; entries: 0
- **FreeHunter** (FreeHunter-active.m3u): LOAD_FAILED; entries: 0
- **Rokonip** (Rokonip-active.m3u): LOAD_FAILED; entries: 0
- **Bulutindia** (Bulutindia-active.m3u): LOAD_FAILED; entries: 0
- **AynaOTT** (AynaOTT-active.m3u): LOAD_FAILED; entries: 0
- **Doubo Bangla** (Doubo-Bangla-active.m3u): LOAD_FAILED; entries: 0
- **Doubo India** (Doubo-India-active.m3u): LOAD_FAILED; entries: 0
- **Dearbulut India** (Dearbulut-India-active.m3u): LOAD_FAILED; entries: 0
- **Dearbulut Bangladesh** (Dearbulut-Bangladesh-active.m3u): LOAD_FAILED; entries: 0
- **DuckKota India** (DuckKota-India-active.m3u): LOAD_FAILED; entries: 0
- **DuckKota Bangladesh** (DuckKota-Bangladesh-active.m3u): LOAD_FAILED; entries: 0
- **Tunnabri BDIX** (Tunnabri-BDIX-active.m3u): LOAD_FAILED; entries: 0
- **Mrgify Clean BDIX** (Mrgify-Clean-BDIX-active.m3u): LOAD_FAILED; entries: 0
- **Temporary current playlist** (temporay.m3u): LOAD_FAILED; entries: 0
- **Bangladesh/India discovery candidates** (reports/alternative-sources-latest.json): LOADED; entries: 245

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
