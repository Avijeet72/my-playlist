# PlayON All-Servers Master Analysis

- Generated UTC: 2026-12-22T17:15:15.199726+00:00
- Configured sources: 8
- Source entries: 5623
- Unique stream URLs: 2500
- Passed initial HTTP/HLS probe: 2080
- Failed: 191
- Uncertain: 229
- Skipped private/local: 0

## Per-server scan
- **PlayON** (Active-PlayON.m3u): LOADED; entries: 759
- **TV Chit** (Tvchit-active.m3u): LOADED; entries: 576
- **Bypass 3** (Bypass-3-active.m3u): LOADED; entries: 755
- **Neoxinic** (neoxinic-active.m3u): LOADED; entries: 495
- **FreeHunter** (FreeHunter-active.m3u): LOADED; entries: 140
- **Rokonip** (Rokonip-active.m3u): LOADED; entries: 922
- **Bulutindia** (Bulutindia-active.m3u): LOADED; entries: 707
- **Temporary current playlist** (temporay.m3u): LOADED; entries: 1269

## Limitations
- Probe success is not a guarantee of actual video playback, region access, or sub-3-second startup.
- Private/BDIX/local addresses are skipped, not labelled dead.
- Same-channel alternate URLs are preserved as repeated EXTINF entries; some players may show duplicates.
- This is a separate candidate playlist. No active source or temporay.m3u is changed.
