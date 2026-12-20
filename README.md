# My Playlist

[![PlayON Auto Playlist Updater](https://github.com/Avijeet72/my-playlist/actions/workflows/playon-auto-update.yml/badge.svg)](https://github.com/Avijeet72/my-playlist/actions/workflows/playon-auto-update.yml)

**Automatic playlist monitoring and refresh**  
GitHub Actions checks the configured playlist sources every hour and can also be started manually.

## Automation

- [View Auto Update workflow and run history](https://github.com/Avijeet72/my-playlist/actions/workflows/playon-auto-update.yml)
- [View latest workflow runs](https://github.com/Avijeet72/my-playlist/actions)

## Generated playlists

These files contain streams marked active by the checker. They are refreshed when the workflow detects valid changes.

| Playlist | Active playlist | Report |
|---|---|---|
| PlayON | [Active-PlayON.m3u](Active-PlayON.m3u) | [Report](playlist-report.json) |
| TV Chit | [Tvchit-active.m3u](Tvchit-active.m3u) | [Report](Tvchit-report.json) |
| Bypass 3 | [Bypass-3-active.m3u](Bypass-3-active.m3u) | [Report](Bypass-3-report.json) |
| Neoxinic | [neoxinic-active.m3u](neoxinic-active.m3u) | [Report](neoxinic-report.json) |
| FreeHunter | [FreeHunter-active.m3u](FreeHunter-active.m3u) | [Report](FreeHunter-report.json) |
| Rokonip | [Rokonip-active.m3u](Rokonip-active.m3u) | [Report](Rokonip-report.json) |

## How it runs

- Scheduled check: hourly.
- Manual run: available from the **Actions** tab using **Run workflow**.
- If there are no playlist changes, the workflow may finish without creating a new commit.
- A green badge means the latest workflow run succeeded; it does not mean every stream in every playlist is guaranteed to play on every device.
