# PlayON Backup Server 4 Report

- Generated UTC: 2027-01-02T14:38:20.850429+00:00
- Qualification: every included URL passed 3/3 attempts
- Channels: 1143
- Passed stream URLs: 1287
- Channels with multiple passed URLs: 106

## Playlist
- `backupserver4.m3u`: one channel entry per normalized channel name, with all fully passed URLs grouped as ordered PlayON source entries.

## Limitations
- Tests run from GitHub Actions runner network, not the user's ISP or device.
- HTTP/HLS probe success does not guarantee uninterrupted video playback or sub-3-second startup.
- Playback, region restrictions, and redistribution permission must be verified separately.
