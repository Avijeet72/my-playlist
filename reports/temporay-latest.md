# PlayON temporary playlist ranking

- Generated UTC: 2026-12-26T16:36:35.007570+00:00
- Channels grouped: 1120
- Unique URLs found: 1011
- URLs tested: 1011
- Kept URLs: 1158
- Strong (3/3): 843
- Medium (2/3): 52
- Weak (1/3): 9
- Uncertain retained: 105
- Confirmed dead and removed: 2

## Ranking policy
- STRONG: passed all 3 checks; ordered by median response time.
- MEDIUM: passed 2 of 3 checks.
- WEAK: passed 1 of 3 checks.
- UNCERTAIN: no successful check, but not confirmed dead; retained at the bottom.
- DEAD: HTTP 404/410 on all 3 checks; removed.

## Limitations
- Latency is measured from the GitHub Actions runner, not the viewer's ISP or device.
- HTTP/HLS checks do not prove full video playback or guarantee sub-3-second startup.
- Only a URL returning HTTP 404/410 on all repeated attempts is removed; timeouts and other errors are retained as uncertain.
- Check stream usage rights and regional availability separately.
