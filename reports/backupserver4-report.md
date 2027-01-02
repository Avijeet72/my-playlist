# PlayON Backup Server 4 Report

- Generated UTC: 2027-01-02T15:08:58.097903+00:00
- Qualification: every included URL passed 3/3 attempts
- Channels: 1130
- Passed stream URLs: 1273
- Channels with multiple passed URLs: 102

## Playlist
- `backupserver4.m3u`: one channel entry per normalized channel name, with all fully passed URLs grouped as ordered PlayON source entries.

## Limitations
- Tests run from GitHub Actions runner network, not the user's ISP or device.
- HTTP/HLS probe success does not guarantee uninterrupted video playback or sub-3-second startup.
- Playback, region restrictions, and redistribution permission must be verified separately.
