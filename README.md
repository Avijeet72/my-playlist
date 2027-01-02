# My Playlist

[![PlayON Auto Playlist Updater](https://github.com/Avijeet72/my-playlist/actions/workflows/playon-auto-update.yml/badge.svg)](https://github.com/Avijeet72/my-playlist/actions/workflows/playon-auto-update.yml)

**Automatic playlist monitoring and refresh**  
GitHub Actions checks every configured playlist source hourly and can also be started manually.

## Add a new server or playlist

You only need to edit **[playon-sources.json](playon-sources.json)**. You do not need to change the Python script or GitHub Actions workflow.

Add one object inside the `playlists` array:

```json
{
  "name": "My New Server",
  "source_url": "https://example.com/my-playlist.m3u",
  "output_file": "MyServer-active.m3u",
  "report_file": "MyServer-report.json"
}
```

Fields:
- `name`: Friendly name shown in the Actions log and report.
- `source_url`: Direct URL to the source M3U playlist. It must be publicly reachable by GitHub Actions.
- `output_file`: Unique filename for the generated active-only playlist.
- `report_file`: Unique filename for its status report.

Use a different `output_file` and `report_file` for every entry. Keep the filenames in the repository root. Save the JSON and push it to `main`; the updater will run automatically. You can also start it manually from the **Actions** tab.

Example: to add another server, copy an existing object, change its name, source URL and two output filenames, then save.

## Automation

- [View Auto Update workflow and run history](https://github.com/Avijeet72/my-playlist/actions/workflows/playon-auto-update.yml)
- [View latest workflow runs](https://github.com/Avijeet72/my-playlist/actions)
- Scheduled check: hourly.
- Manual run: available from the **Actions** tab using **Run workflow**.
- If there are no playlist changes, the workflow may finish without creating a new commit.
- If one source fails, the workflow reports the error and does not push a partial update.
- A safety threshold prevents replacing an existing generated playlist when an unexpectedly tiny fraction of its channels passes the check.

## Current generated playlists

| Playlist | Active playlist | Report |
|---|---|---|
| PlayON | [Active-PlayON.m3u](Active-PlayON.m3u) | [Report](playlist-report.json) |
| TV Chit | [Tvchit-active.m3u](Tvchit-active.m3u) | [Report](Tvchit-report.json) |
| Bypass 3 | [Bypass-3-active.m3u](Bypass-3-active.m3u) | [Report](Bypass-3-report.json) |
| Neoxinic | [neoxinic-active.m3u](neoxinic-active.m3u) | [Report](neoxinic-report.json) |
| FreeHunter | [FreeHunter-active.m3u](FreeHunter-active.m3u) | [Report](FreeHunter-report.json) |
| Rokonip | [Rokonip-active.m3u](Rokonip-active.m3u) | [Report](Rokonip-report.json) |

A green badge means the latest workflow run succeeded; it does not guarantee every stream will play on every device.
