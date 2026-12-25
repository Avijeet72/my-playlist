# PlayON temporary playlist ranking

- Generated UTC: 2026-12-25T23:10:26.971540+00:00
- Channels grouped: 1135
- Unique URLs found: 1026
- URLs tested: 1026
- Kept URLs: 1166
- Strong (3/3): 827
- Medium (2/3): 71
- Weak (1/3): 16
- Uncertain retained: 102
- Confirmed dead and removed: 10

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
