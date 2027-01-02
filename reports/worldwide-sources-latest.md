# PlayON Worldwide Source Discovery

- Generated UTC: 2026-12-26T16:50:47.054467+00:00
- Repositories found/scanned: 249/220
- Playlist files scanned (GitHub + external catalogs): 500
- External catalog M3U files scanned: 172
- Unique channel/URL candidates: 800
- Probe verified (at least 2/3): 544
- Worldwide access verified: 0 (regional probes not configured)

## Quality counts
- STRONG: 514
- MEDIUM: 1
- WEAK: 29
- UNCERTAIN: 150
- DEAD: 106

## External catalog adapters
- Doubo M3U playlists discovered: 426; scanned: 172.
- TVEPG is recorded as EPG metadata only; it is not a source of playable stream URLs. DRM/session examples are excluded.

## Country-wise passed playlists
Direct M3U links are generated in playlists/countries/ and indexed in playlists/COUNTRY-PLAYLISTS.md.
Country classification uses canonical country names across explicit group-title, tvg-id suffix/token, country-named source files, and curated exact channel identities. Country names are normalized so aliases such as USA/United States, UK/United Kingdom, UAE/United Arab Emirates, and Bangladesh/BDIX cannot create duplicate country playlists.
Weak or ambiguous clues remain Unclassified. Only candidates passing at least 2 of 3 probes are published; country-level regional access is not tested.
Only probe-verified entries (at least 2/3 attempts) are included; regional access is still not tested.

## Regional verification
India, Bangladesh, Singapore, UK, USA, Germany, UAE and Japan are explicitly marked NOT TESTED.
This runner is single-region. Do not interpret a successful probe as worldwide availability.

## Review rules
- STRONG: 3/3 media probes pass and average response time is at most 2.5 seconds.
- MEDIUM: 3/3 pass and average response time is at most 6 seconds.
- WEAK: 3/3 slower than 6 seconds, or 2/3 pass.
- UNCERTAIN: fewer than 2/3 pass, or access/response is inconclusive.
- DEAD: all 3 independent attempts explicitly return HTTP 404 or 410.
- Probe verified does not mean full playback verified or rights-cleared.

## Welcome to PlayZ TV
- EXTINF: #EXTINF:-1 tvg-name="Welcome to PlayZ TV" group-title="Welcome to PlayZ TV | New App" tvg-logo="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgyniKyW9pUz1OKx5bgzLASwGVSuP0e7hX9FxVMTJMHxhu8X0tpucgSplBZgM8pCYrJJH0P2_dTC1-wzp4mMUU4sKnOzghGPCwWdbYOOa4jTyhpr7ydNj-UK-bc56IMsk2H3WZJ-SzSZIk0dTpyABCFR2_zjC2_c86W1pv7odFBT_Y-hyJs62g-3zCJkPGd/s1024/1000398131.png",Welcome to PlayZ TV
- tvg-name: Welcome to PlayZ TV
- tvg-id: not set
- Logo: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgyniKyW9pUz1OKx5bgzLASwGVSuP0e7hX9FxVMTJMHxhu8X0tpucgSplBZgM8pCYrJJH0P2_dTC1-wzp4mMUU4sKnOzghGPCwWdbYOOa4jTyhpr7ydNj-UK-bc56IMsk2H3WZJ-SzSZIk0dTpyABCFR2_zjC2_c86W1pv7odFBT_Y-hyJs62g-3zCJkPGd/s1024/1000398131.png
- Group: Welcome to PlayZ TV | New App
- Stream: https://playztv.pages.dev/promo/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.073s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Ekushey TV
- EXTINF: #EXTINF:-1 tvg-logo="https://s4.gifyu.com/images/image534fa27d7683f33d.png" group-title="Akash Go",Ekushey TV
- tvg-name: not set
- tvg-id: not set
- Logo: https://s4.gifyu.com/images/image534fa27d7683f33d.png
- Group: Akash Go
- Stream: http://210.4.72.204/hls-live/livepkgr/_definst_/liveevent/livestream3.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.711s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Deepto TV
- EXTINF: #EXTINF:-1 tvg-logo="https://upload.wikimedia.org/wikipedia/en/3/31/Deepto_TV_logo.png" group-title="Akash Go",Deepto TV
- tvg-name: not set
- tvg-id: not set
- Logo: https://upload.wikimedia.org/wikipedia/en/3/31/Deepto_TV_logo.png
- Group: Akash Go
- Stream: https://byphdgllyk.gpcdn.net/hls/deeptotv/0_1/index.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Deshe Bideshe
- EXTINF: #EXTINF:-1 tvg-logo="https://pbs.twimg.com/profile_images/739539785304281088/zMwNO936_400x400.jpg" group-title="BANGLA",Deshe Bideshe
- tvg-name: not set
- tvg-id: not set
- Logo: https://pbs.twimg.com/profile_images/739539785304281088/zMwNO936_400x400.jpg
- Group: BANGLA
- Stream: https://dbcanada.sonarbanglatv.com/deshebideshe/dbtv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.175s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## BBC News
- EXTINF: #EXTINF:-1 tvg-logo="https://seeklogo.com/images/B/bbc-news-logo-8648ABD044-seeklogo.com.png" group-title="Akash Go",BBC News
- tvg-name: not set
- tvg-id: not set
- Logo: https://seeklogo.com/images/B/bbc-news-logo-8648ABD044-seeklogo.com.png
- Group: Akash Go
- Stream: https://cdn4.skygo.mn/live/disk1/BBC_News/HLSv3-FTA/BBC_News-avc1_3000000=8-mp4a_208000_eng=2.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: UK / MEDIUM / curated_exact_channel_identity
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## MUSIC BANGLA
- EXTINF: #EXTINF:-1 group-title="Bangla" tvg-id="MUSICBANGLA" tvg-logo="https://static.wikia.nocookie.net/logopedia/images/7/75/Music_Bangla_new.jpeg",MUSIC BANGLA
- tvg-name: not set
- tvg-id: MUSICBANGLA
- Logo: https://static.wikia.nocookie.net/logopedia/images/7/75/Music_Bangla_new.jpeg
- Group: Bangla
- Stream: http://live.matribhumitv.com/music-bangla/index.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## MY TV
- EXTINF: #EXTINF:-1 group-title="Bangla" tvg-id="deshitv.bd" tvg-logo="https://raw.githubusercontent.com/subirkumarpaul/Logo/main/My%20TV.svg.png",MY TV
- tvg-name: not set
- tvg-id: deshitv.bd
- Logo: https://raw.githubusercontent.com/subirkumarpaul/Logo/main/My%20TV.svg.png
- Group: Bangla
- Stream: https://mytvbangla.com/0.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: URLError, URLError, URLError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / country_code_suffix_in_tvg_id
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## MAASRANGA HD
- EXTINF: #EXTINF:-1 group-title="Bangla" tvg-id="MAASRANGA.bd" tvg-logo="https://static.wikia.nocookie.net/etv-gspn-bangla/images/a/a3/Maasranga_TV_HD_logo.png",MAASRANGA HD
- tvg-name: not set
- tvg-id: MAASRANGA.bd
- Logo: https://static.wikia.nocookie.net/etv-gspn-bangla/images/a/a3/Maasranga_TV_HD_logo.png
- Group: Bangla
- Stream: http://mtv.sunplex.live/MAASRANGA-TV/index.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / country_code_suffix_in_tvg_id
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## T Sports Live 01
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://image.tsports.com/images/mobile_thumbnail/1761718928-1750064430-LIVE.jpg", T Sports Live 01
- tvg-name: not set
- tvg-id: not set
- Logo: https://image.tsports.com/images/mobile_thumbnail/1761718928-1750064430-LIVE.jpg
- Group: Sports
- Stream: https://live.tsports.com/mobile_hls/tsports_live_1/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## T Sports (1080p) (1) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2)
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports (1080p) (1) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2) (2)
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: https://tvsen5.aynaott.com/TnMn5kZz8aLm/index.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## T Sports (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3)
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3) (3)
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: https://tvsen5.aynaott.com/TnMn5kZz8aLm/tracks-v1a1/mono.ts.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## T Sports HD (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4)
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports HD (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4) (4)
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: http://103.135.253.32:8080/T-SPORTS-FULL-HD/tracks-v1a1/mono.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: URLError, URLError, URLError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## T Sports HD (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5)
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports HD (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5) (5)
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: http://rgkkw.live:80/live/1Aoen7elp5/IgMJ60tmAa/130714.ts
- Tier: STRONG (3/3 passed)
- Average latency: 1.034s
- Probe results: http_media_response_pass, http_media_response_pass, http_media_response_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## T Sports 7 (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6)
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports 7 (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6) (6)
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: https://live-us1.thaimomo.com/live-as/chtsport-1/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.067s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## T Sports HD (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7)
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports HD (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7) (7)
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: https://s1.itcnbd.live/T-Sports-HD/tracks-v1a1/mono.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## T Sports HD (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8)
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports HD (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8) (8)
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: https://tvsen5.aynaott.com/TnMn5kZz8aLmjklkk/index.m3u8#skym3u.dev
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## T Sports HD (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9)
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports HD (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9) (9)
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: http://rgkkw.live/live/1Aoen7elp5/IgMJ60tmAa/130714.ts
- Tier: STRONG (3/3 passed)
- Average latency: 0.953s
- Probe results: http_media_response_pass, http_media_response_pass, http_media_response_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## T Sports (720p) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10)
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports (720p) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10) (10)
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: https://rangdhonulive.samiulislamabhi.workers.dev/TSportsSD/tracks-v1a1/mono.ts.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_451, http_451, http_451
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## T Sports HD (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11)
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports HD (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11) (11)
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: https://ay-obiram.emonsa4.workers.dev/t-sports-hd.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Zee Bangla
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/kK2aX5UBrjBfS2_RBcKf/posters/ba5dd8dc-4f87-414a-b57f-c9ecdeda5253.png",[BD] Zee Bangla
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/kK2aX5UBrjBfS2_RBcKf/posters/ba5dd8dc-4f87-414a-b57f-c9ecdeda5253.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/zee_bangla/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] HUM
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/0C63X5UBv9knK3AHxaOs/posters/6dce1143-1045-4fec-ac4f-86d2bfb32447.png",[BD] HUM
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/0C63X5UBv9knK3AHxaOs/posters/6dce1143-1045-4fec-ac4f-86d2bfb32447.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/hum_tv/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] HUM Masala
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/T9O9X5UBm1RY_In7UXFv/posters/30e0f372-eb3e-4cf9-be1e-b196a40c2fc7.png",[BD] HUM Masala
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/T9O9X5UBm1RY_In7UXFv/posters/30e0f372-eb3e-4cf9-be1e-b196a40c2fc7.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/hum_masala/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] HUM Sitaray
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/WtPBX5UBm1RY_In7mXEU/posters/188d51f6-aeef-41ed-835b-e25ff911e209.png",[BD] HUM Sitaray
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/WtPBX5UBm1RY_In7mXEU/posters/188d51f6-aeef-41ed-835b-e25ff911e209.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/hum_sitaray/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Sony Aath
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/xi6xX5UBv9knK3AH9aMk/posters/f4db1c12-b10f-46e8-a09b-e0efb8820970.png",[BD] Sony Aath
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/xi6xX5UBv9knK3AH9aMk/posters/f4db1c12-b10f-46e8-a09b-e0efb8820970.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/sonyaath/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Zee Anmol
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/7x0Jd5YBEef-9-uVv_Gy/posters/f9c07bfc-9fde-40d0-91a1-e28c5840f400.png",[BD] Zee Anmol
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/7x0Jd5YBEef-9-uVv_Gy/posters/f9c07bfc-9fde-40d0-91a1-e28c5840f400.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/zee_anmol/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] B4U Music
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/PS6F-JQBv9knK3AHqjVz/posters/0f83ee72-be0f-4861-94df-30b158d3df8d.webp",[BD] B4U Music
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/PS6F-JQBv9knK3AHqjVz/posters/0f83ee72-be0f-4861-94df-30b158d3df8d.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/b4u_music/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Zing
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/DK8dd5YBrjBfS2_Ru22e/posters/a4e57fd0-1853-4540-a9bc-0265ee43b5cb.png",[BD] Zing
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/DK8dd5YBrjBfS2_Ru22e/posters/a4e57fd0-1853-4540-a9bc-0265ee43b5cb.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/zing_sd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Sony Entertainment Television HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/-y50-JQBv9knK3AHLzSn/posters/0ab48ac0-ec84-4ca2-9601-746ff3cb809e.webp",[BD] Sony Entertainment Television HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/-y50-JQBv9knK3AHLzSn/posters/0ab48ac0-ec84-4ca2-9601-746ff3cb809e.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/sonyentertainmnt_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Sony SAB HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/ES55-JQBv9knK3AHNDWC/posters/13411be9-62b9-4a99-a062-b6e91dfb1099.webp",[BD] Sony SAB HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/ES55-JQBv9knK3AHNDWC/posters/13411be9-62b9-4a99-a062-b6e91dfb1099.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/sonysab_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Zee TV HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/ltPQX5UBm1RY_In7b3F1/posters/d039d9df-9877-4969-a0b6-56888ebe2385.png",[BD] Zee TV HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/ltPQX5UBm1RY_In7b3F1/posters/d039d9df-9877-4969-a0b6-56888ebe2385.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/zee_tv_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] &TV HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/5cwRnZUBtpl-Sbt7wWrN/posters/5779ade3-e9ba-4107-b3da-bae6f891500a.png",[BD] &TV HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/5cwRnZUBtpl-Sbt7wWrN/posters/5779ade3-e9ba-4107-b3da-bae6f891500a.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/and_tv_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Sony Entertainment Television
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/2S5t-JQBv9knK3AHJTTW/posters/ae74f943-77c9-4395-a16c-8ed84b439080.webp",[BD] Sony Entertainment Television
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/2S5t-JQBv9knK3AHJTTW/posters/ae74f943-77c9-4395-a16c-8ed84b439080.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/sony_entertainment/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Toffee Movies
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/b60Ss5UBrjBfS2_RJPb8/posters/c68ede73-0be0-41b7-9130-9628a16f2feb.png",[BD] Toffee Movies
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/b60Ss5UBrjBfS2_RJPb8/posters/c68ede73-0be0-41b7-9130-9628a16f2feb.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/toffee_movie/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] EPL channel 1
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/JS1AqZgBNnOkwJLWlwg-/posters/422aab01-e52c-4bf4-96a0-6b871220df47.png",[BD] EPL channel 1
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/JS1AqZgBNnOkwJLWlwg-/posters/422aab01-e52c-4bf4-96a0-6b871220df47.png
- Group: [LIVE] BDIX ♛
- Stream: https://mprod-cdn.toffeelive.com/live/match-1/index.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] EPL channel 2
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Mi1QqZgBNnOkwJLWxggo/posters/2ae06ecb-d614-4f15-b4a9-340cd2403ad6.png",[BD] EPL channel 2
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Mi1QqZgBNnOkwJLWxggo/posters/2ae06ecb-d614-4f15-b4a9-340cd2403ad6.png
- Group: [LIVE] BDIX ♛
- Stream: https://mprod-cdn.toffeelive.com/live/match-2/index.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] EPL channel 3
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Pi1TqZgBNnOkwJLWVggf/posters/a8d98553-8fea-4409-b505-9e3e6db99ab4.png",[BD] EPL channel 3
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Pi1TqZgBNnOkwJLWVggf/posters/a8d98553-8fea-4409-b505-9e3e6db99ab4.png
- Group: [LIVE] BDIX ♛
- Stream: https://mprod-cdn.toffeelive.com/live/match-3/index.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] EPL Channel 4
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/OyEz-ZgBEef-9-uVnhcx/posters/c3aef301-34bf-4e24-8e42-66ba4852b8cf.png",[BD] EPL Channel 4
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/OyEz-ZgBEef-9-uVnhcx/posters/c3aef301-34bf-4e24-8e42-66ba4852b8cf.png
- Group: [LIVE] BDIX ♛
- Stream: https://mprod-cdn.toffeelive.com/live/match-4/index.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] EPL Channel 5
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/6CHi_5gBEef-9-uV-Bx_/posters/490dfa71-1bba-4480-9252-3d33871a5993.png",[BD] EPL Channel 5
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/6CHi_5gBEef-9-uV-Bx_/posters/490dfa71-1bba-4480-9252-3d33871a5993.png
- Group: [LIVE] BDIX ♛
- Stream: https://mprod-cdn.toffeelive.com/live/match-5/index.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Sony Ten Sports 1 HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/py5j-JQBv9knK3AHxDTY/posters/ea3358b9-2bec-4615-a889-daa2e396c74c.webp",[BD] Sony Ten Sports 1 HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/py5j-JQBv9knK3AHxDTY/posters/ea3358b9-2bec-4615-a889-daa2e396c74c.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/sony_sports_1_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Sony Ten Sports 5 HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/vi5n-JQBv9knK3AHqzTC/posters/d171fd4d-0369-4213-b0c5-e241974f5459.png",[BD] Sony Ten Sports 5 HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/vi5n-JQBv9knK3AHqzTC/posters/d171fd4d-0369-4213-b0c5-e241974f5459.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/sony_sports_5_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Sony Ten Cricket
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/ra2x_pQBrjBfS2_RWG9l/posters/795170c2-ec78-457e-9fa0-54a23d23361c.webp",[BD] Sony Ten Cricket
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/ra2x_pQBrjBfS2_RWG9l/posters/795170c2-ec78-457e-9fa0-54a23d23361c.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/ten_cricket/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Eurosport HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Uy6Q-JQBv9knK3AHcDUQ/posters/01709bcd-6d53-4710-a64f-bc49cecf1d61.webp",[BD] Eurosport HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Uy6Q-JQBv9knK3AHcDUQ/posters/01709bcd-6d53-4710-a64f-bc49cecf1d61.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/euro_sports_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Sony MAX HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Ai51-JQBv9knK3AH_jWs/posters/663e52a6-1a9f-4458-b4aa-7c03d84972f1.webp",[BD] Sony MAX HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Ai51-JQBv9knK3AH_jWs/posters/663e52a6-1a9f-4458-b4aa-7c03d84972f1.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/sony_max_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Sony MAX
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Ay52-JQBv9knK3AHFDWt/posters/00afb30b-3c19-4c4c-abd8-891db94e4767.webp",[BD] Sony MAX
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Ay52-JQBv9knK3AHFDWt/posters/00afb30b-3c19-4c4c-abd8-891db94e4767.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/sony_max/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Sony PIX HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Ly6C-JQBv9knK3AHOjXt/posters/252e64ca-8d99-46e7-a951-e10c1703c11d.webp",[BD] Sony PIX HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Ly6C-JQBv9knK3AHOjXt/posters/252e64ca-8d99-46e7-a951-e10c1703c11d.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/sonypix_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Zee Cafe
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/U3QEd5YBcqxnFHJBpYzc/posters/8bc7ae1b-1a46-4b76-bdb1-13c7dbd3a95c.png",[BD] Zee Cafe
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/U3QEd5YBcqxnFHJBpYzc/posters/8bc7ae1b-1a46-4b76-bdb1-13c7dbd3a95c.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/zee_cafe_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] B4U Movies APAC
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/PC6F-JQBv9knK3AHlTUO/posters/fb0243ba-39a0-4101-a78c-c197be550c6c.webp",[BD] B4U Movies APAC
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/PC6F-JQBv9knK3AHlTUO/posters/fb0243ba-39a0-4101-a78c-c197be550c6c.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/b4u_movies/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Sony MAX 2
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Ii5_-JQBv9knK3AHLDV3/posters/d961cc87-81b6-4b30-8414-8c0af2774818.webp",[BD] Sony MAX 2
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Ii5_-JQBv9knK3AHLDV3/posters/d961cc87-81b6-4b30-8414-8c0af2774818.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/sonymax_2/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Zee Bangla Cinema
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/-C7MX5UBv9knK3AHdKOi/posters/e37fef13-9bf3-4ecc-8b74-fca091874fa0.png",[BD] Zee Bangla Cinema
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/-C7MX5UBv9knK3AHdKOi/posters/e37fef13-9bf3-4ecc-8b74-fca091874fa0.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/zee_bangla_cinema/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Zee Cinema HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/5y7HX5UBv9knK3AHs6Nk/posters/7582fb79-c15f-4247-ba5b-1d2dd27f3d71.png",[BD] Zee Cinema HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/5y7HX5UBv9knK3AHs6Nk/posters/7582fb79-c15f-4247-ba5b-1d2dd27f3d71.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/zee_cinema_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] & Pictures HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/QMwWnZUBtpl-Sbt7S2sx/posters/8cad9a82-842a-47bf-a060-f17011f11c07.png",[BD] & Pictures HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/QMwWnZUBtpl-Sbt7S2sx/posters/8cad9a82-842a-47bf-a060-f17011f11c07.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/andpicture_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Zee Bollywood
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/OnSlPJYBcqxnFHJB6lFX/posters/d9ccb2a6-227f-4a41-8714-efaddab5cf5e.png",[BD] Zee Bollywood
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/OnSlPJYBcqxnFHJB6lFX/posters/d9ccb2a6-227f-4a41-8714-efaddab5cf5e.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/zee_bollywood/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Zee Action
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Pc3RD5YBtpl-Sbt7doxr/posters/33d667ae-bcc3-4f6b-b376-76c552136923.png",[BD] Zee Action
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Pc3RD5YBtpl-Sbt7doxr/posters/33d667ae-bcc3-4f6b-b376-76c552136923.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/zee_action/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] CNN
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/VC6Q-JQBv9knK3AHhTXt/posters/63e79814-8fcf-4c3e-bb66-408b2a402613.webp",[BD] CNN
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/VC6Q-JQBv9knK3AHhTXt/posters/63e79814-8fcf-4c3e-bb66-408b2a402613.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/cnn/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] TLC HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/7S6j-JQBv9knK3AHbzXC/posters/0973097c-bc5c-4b28-aaca-f04d6f6cb5e2.webp",[BD] TLC HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/7S6j-JQBv9knK3AHbzXC/posters/0973097c-bc5c-4b28-aaca-f04d6f6cb5e2.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/tlc_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] TLC
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/7C6j-JQBv9knK3AHVzUA/posters/e8f84105-5efe-4e91-a0d4-18a0849cf2f2.webp",[BD] TLC
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/7C6j-JQBv9knK3AHVzUA/posters/e8f84105-5efe-4e91-a0d4-18a0849cf2f2.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/tlc_sd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Animal Planet
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Ny61-JQBv9knK3AHgzZ7/posters/0909b36a-afd5-426a-93b3-4512800977db.webp",[BD] Animal Planet
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Ny61-JQBv9knK3AHgzZ7/posters/0909b36a-afd5-426a-93b3-4512800977db.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/animal_planet_sd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Animal Planet HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Ni61-JQBv9knK3AHcDYc/posters/c16e8633-6b2a-401a-9cd6-ac26a4fcdedb.webp",[BD] Animal Planet HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Ni61-JQBv9knK3AHcDYc/posters/c16e8633-6b2a-401a-9cd6-ac26a4fcdedb.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/animal_planet_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Sony BBC Earth HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/MC6C-JQBv9knK3AHUzUT/posters/a8c32fd3-2ba7-437c-85ac-de2f1b2fa6ca.webp",[BD] Sony BBC Earth HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/MC6C-JQBv9knK3AHUzUT/posters/a8c32fd3-2ba7-437c-85ac-de2f1b2fa6ca.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/sonybbc_earth_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Discovery
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/KS6x-JQBv9knK3AHwDZy/posters/6594d216-aaca-4eee-b6f5-bbc6b80feb15.webp",[BD] Discovery
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/KS6x-JQBv9knK3AHwDZy/posters/6594d216-aaca-4eee-b6f5-bbc6b80feb15.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/discovery_sd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Discovery HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/KC6x-JQBv9knK3AHqjYc/posters/55e554f1-dbbb-47bd-97fe-fca878726c4c.webp",[BD] Discovery HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/KC6x-JQBv9knK3AHqjYc/posters/55e554f1-dbbb-47bd-97fe-fca878726c4c.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/discovery_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Discovery Science
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/AS6s-JQBv9knK3AHDTZb/posters/eab8fd0f-9351-464c-b45e-332f38b49f4b.webp",[BD] Discovery Science
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/AS6s-JQBv9knK3AHDTZb/posters/eab8fd0f-9351-464c-b45e-332f38b49f4b.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/discovery_science/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Discovery Turbo
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Ay6s-JQBv9knK3AHJTY1/posters/e8f65578-e82d-4e4a-a1ff-073becc5bd71.webp",[BD] Discovery Turbo
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/Ay6s-JQBv9knK3AHJTY1/posters/e8f65578-e82d-4e4a-a1ff-073becc5bd71.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/discovery_turbo/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Investigation Discovery HD
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/ay7uX5UBv9knK3AHs6TI/posters/deb3c186-b2e1-4a91-aafb-d86f9128b851.png",[BD] Investigation Discovery HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/ay7uX5UBv9knK3AHs6TI/posters/deb3c186-b2e1-4a91-aafb-d86f9128b851.png
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/discovary_investigation_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Cartoon Network
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/mC6W-JQBv9knK3AHfDWA/posters/d2a02d82-fde4-4769-a6d9-95c0560e2120.webp",[BD] Cartoon Network
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/mC6W-JQBv9knK3AHfDWA/posters/d2a02d82-fde4-4769-a6d9-95c0560e2120.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/cartoon_network_sd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Cartoon Network HD +
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/1y6e-JQBv9knK3AHNDWb/posters/ee9ba01b-1bcf-436b-b273-7b857f0810fb.webp",[BD] Cartoon Network HD +
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/1y6e-JQBv9knK3AHNDWb/posters/ee9ba01b-1bcf-436b-b273-7b857f0810fb.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/cartoon_network_hd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Discovery Kids
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/1i6e-JQBv9knK3AHHTXR/posters/325887a7-84ea-4cf9-a6fd-6111ddc25671.webp",[BD] Discovery Kids
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/1i6e-JQBv9knK3AHHTXR/posters/325887a7-84ea-4cf9-a6fd-6111ddc25671.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/discovery_kids/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] POGO
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/ny6W-JQBv9knK3AHujXC/posters/7e7c2afe-a663-4c09-983a-2d0fa0f1ca9a.webp",[BD] POGO
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/ny6W-JQBv9knK3AHujXC/posters/7e7c2afe-a663-4c09-983a-2d0fa0f1ca9a.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/pogo_sd/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## [BD] Sony YAY
- EXTINF: #EXTINF:-1 group-title="[LIVE] BDIX ♛" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/IC5_-JQBv9knK3AHFDXh/posters/36df4012-80f2-4a98-9970-3b663f62093f.webp",[BD] Sony YAY
- tvg-name: not set
- tvg-id: not set
- Logo: https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/IC5_-JQBv9knK3AHFDXh/posters/36df4012-80f2-4a98-9970-3b663f62093f.webp
- Group: [LIVE] BDIX ♛
- Stream: https://bldcmprod-cdn.toffeelive.com/cdn/live/sonyyay/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## OFF | Welcome to PlayZ TV
- EXTINF: #EXTINF:-1 tvg-name="Welcome to PlayZ TV" group-title="Sports" tvg-logo="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgyniKyW9pUz1OKx5bgzLASwGVSuP0e7hX9FxVMTJMHxhu8X0tpucgSplBZgM8pCYrJJH0P2_dTC1-wzp4mMUU4sKnOzghGPCwWdbYOOa4jTyhpr7ydNj-UK-bc56IMsk2H3WZJ-SzSZIk0dTpyABCFR2_zjC2_c86W1pv7odFBT_Y-hyJs62g-3zCJkPGd/s1024/1000398131.png",OFF | Welcome to PlayZ TV
- tvg-name: Welcome to PlayZ TV
- tvg-id: not set
- Logo: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgyniKyW9pUz1OKx5bgzLASwGVSuP0e7hX9FxVMTJMHxhu8X0tpucgSplBZgM8pCYrJJH0P2_dTC1-wzp4mMUU4sKnOzghGPCwWdbYOOa4jTyhpr7ydNj-UK-bc56IMsk2H3WZJ-SzSZIk0dTpyABCFR2_zjC2_c86W1pv7odFBT_Y-hyJs62g-3zCJkPGd/s1024/1000398131.png
- Group: Sports
- Stream: https://tvsen7.aynaott.com/zY3hJ7pQ2vM5gD8s/index.m3u8?e=1784102508&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&ip=52.157.32.49&token=58eaaf823b8b124213229ac251f2efbc
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Unite8 Sports 1
- EXTINF: #EXTINF:-1 tvg-id="f27de012-0785-4152-892a-014a497e234e" tvg-name="Unite8 Sports 1" tvg-logo="https://s3.aynaott.com/storage/4380e37cf05dc85035434fe0e395974d" group-title="Sports",Unite8 Sports 1
- tvg-name: Unite8 Sports 1
- tvg-id: f27de012-0785-4152-892a-014a497e234e
- Logo: https://s3.aynaott.com/storage/4380e37cf05dc85035434fe0e395974d
- Group: Sports
- Stream: https://tvsen6.aynaott.com/superlaliga/index.m3u8?e=1784102509&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=b6e220b27addbd7e852fe6671bff5738
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Unite8 Sports 2
- EXTINF: #EXTINF:-1 tvg-id="e9943a0d-a64f-4da6-9a12-023d604dc6b1" tvg-name="Unite8 Sports 2" tvg-logo="https://s3.aynaott.com/storage/bec77d9ab072a37a8912d9d4f9853298" group-title="Sports",Unite8 Sports 2
- tvg-name: Unite8 Sports 2
- tvg-id: e9943a0d-a64f-4da6-9a12-023d604dc6b1
- Logo: https://s3.aynaott.com/storage/bec77d9ab072a37a8912d9d4f9853298
- Group: Sports
- Stream: https://tvsen7.aynaott.com/Sports1/index.m3u8?e=1784102510&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&ip=52.157.32.49&token=3d148447575a06fa99eb4be6e5d9a318
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## FIFA+
- EXTINF: #EXTINF:-1 tvg-id="0a652ee3-b148-46d8-8cea-bed74d997b6c" tvg-name="FIFA+" tvg-logo="https://s3.aynaott.com/storage/dc25a8382341855cd9847537971d869c" group-title="Sports",FIFA+
- tvg-name: FIFA+
- tvg-id: 0a652ee3-b148-46d8-8cea-bed74d997b6c
- Logo: https://s3.aynaott.com/storage/dc25a8382341855cd9847537971d869c
- Group: Sports
- Stream: https://4397879b.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/UmFrdXRlblRWLWRlX0ZJRkFQbHVzR2VybWFuX0hMUw/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.109s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Bein Sports 1
- EXTINF: #EXTINF:-1 tvg-id="ca3fc4a9-af30-4a81-b915-239d8f975a85" tvg-name="Bein Sports 1" tvg-logo="https://s3.aynaott.com/storage/3f60ee0c945319f264361f201a52ed49" group-title="Sports",Bein Sports 1
- tvg-name: Bein Sports 1
- tvg-id: ca3fc4a9-af30-4a81-b915-239d8f975a85
- Logo: https://s3.aynaott.com/storage/3f60ee0c945319f264361f201a52ed49
- Group: Sports
- Stream: https://1nyaler.streamhostingcdn.top/stream/23/index.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Willow TV
- EXTINF: #EXTINF:-1 tvg-id="abfabaee-3898-4279-8645-3da5b0232867" tvg-name="Willow TV" tvg-logo="https://s3.aynaott.com/storage/94a778ec3219f7eb54bdf1ee07a95788" group-title="Sports",Willow TV
- tvg-name: Willow TV
- tvg-id: abfabaee-3898-4279-8645-3da5b0232867
- Logo: https://s3.aynaott.com/storage/94a778ec3219f7eb54bdf1ee07a95788
- Group: Sports
- Stream: https://tvsen5.aynaott.com/willowhd/index.m3u8?e=1784102512&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=7058af1b60fb3bcfd7f687bf5b7866aa
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## A sports
- EXTINF: #EXTINF:-1 tvg-id="a3d48c46-7902-45e2-abf9-0fab60c4d117" tvg-name="A sports" tvg-logo="https://s3.aynaott.com/storage/64de30d2df9b2a888cb73f17614a9a8b" group-title="Sports",A sports
- tvg-name: A sports
- tvg-id: a3d48c46-7902-45e2-abf9-0fab60c4d117
- Logo: https://s3.aynaott.com/storage/64de30d2df9b2a888cb73f17614a9a8b
- Group: Sports
- Stream: https://tvsen6.aynaott.com/zv68oqPDu7MZZwmHhRxt/index.m3u8?e=1784102512&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=968935df4fd0678de5d7fe392c0610d9
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Fox Sports 2
- EXTINF: #EXTINF:-1 tvg-id="93c7e57d-e666-488a-aec9-a339a7e5eb74" tvg-name="Fox Sports 2" tvg-logo="https://s3.aynaott.com/storage/da4282cd107cc3d40efadae488b187e5" group-title="Sports",Fox Sports 2
- tvg-name: Fox Sports 2
- tvg-id: 93c7e57d-e666-488a-aec9-a339a7e5eb74
- Logo: https://s3.aynaott.com/storage/da4282cd107cc3d40efadae488b187e5
- Group: Sports
- Stream: https://tvsen7.aynaott.com/foxsports2/index.m3u8?e=1784102513&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=d99d64707b3804bb93d8e2a7dc7c2ec3
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Sports First TV
- EXTINF: #EXTINF:-1 tvg-id="79ce27a8-bbfa-4661-a6ff-e6006e1510a3" tvg-name="Sports First TV" tvg-logo="https://s3.aynaott.com/storage/748d28752dcf95740561f1ac39e15fc3" group-title="Sports",Sports First TV
- tvg-name: Sports First TV
- tvg-id: 79ce27a8-bbfa-4661-a6ff-e6006e1510a3
- Logo: https://s3.aynaott.com/storage/748d28752dcf95740561f1ac39e15fc3
- Group: Sports
- Stream: https://d4ddgdmj1cvnm.cloudfront.net/scheduler/scheduleMaster/409.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.086s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NBC Sports
- EXTINF: #EXTINF:-1 tvg-id="9f230f21-7a07-4b80-b845-77f9327ddad3" tvg-name="NBC Sports" tvg-logo="https://s3.aynaott.com/storage/0a241a80bf51d2c3b3722531706ce086" group-title="Sports",NBC Sports
- tvg-name: NBC Sports
- tvg-id: 9f230f21-7a07-4b80-b845-77f9327ddad3
- Logo: https://s3.aynaott.com/storage/0a241a80bf51d2c3b3722531706ce086
- Group: Sports
- Stream: https://xumo-xumoent-vc-122-sjv70.fast.nbcuni.com/live/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.05s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Bein Sports
- EXTINF: #EXTINF:-1 tvg-id="490e6a84-17e2-42bb-8725-66af0c067239" tvg-name="Bein Sports" tvg-logo="https://s3.aynaott.com/storage/04a56bc13c4c486ad4a4d82a1e00fd73" group-title="Sports",Bein Sports
- tvg-name: Bein Sports
- tvg-id: 490e6a84-17e2-42bb-8725-66af0c067239
- Logo: https://s3.aynaott.com/storage/04a56bc13c4c486ad4a4d82a1e00fd73
- Group: Sports
- Stream: https://tvsen6.aynaott.com/beinsports/index.m3u8?e=1784102515&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=67d5960a5b93b5cfcf562312b4627330
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Sports Grid
- EXTINF: #EXTINF:-1 tvg-id="d49b0b2b-0132-4fd8-be49-88145477ee1d" tvg-name="Sports Grid" tvg-logo="https://s3.aynaott.com/storage/1aa37e387ed56a1260b285558eec7c46" group-title="Sports",Sports Grid
- tvg-name: Sports Grid
- tvg-id: d49b0b2b-0132-4fd8-be49-88145477ee1d
- Logo: https://s3.aynaott.com/storage/1aa37e387ed56a1260b285558eec7c46
- Group: Sports
- Stream: https://tvsen6.aynaott.com/SportsGrid/index.m3u8?e=1784102516&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=805223f37eb8e43994f002e68e736eea
- Tier: STRONG (3/3 passed)
- Average latency: 0.839s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Goal TV
- EXTINF: #EXTINF:-1 tvg-id="8cf7e03a-c0c4-4373-8b4f-d2f0c809472c" tvg-name="Goal TV" tvg-logo="https://s3.aynaott.com/storage/495e1816602db61aa4c2a348a257bd0a" group-title="Sports",Goal TV
- tvg-name: Goal TV
- tvg-id: 8cf7e03a-c0c4-4373-8b4f-d2f0c809472c
- Logo: https://s3.aynaott.com/storage/495e1816602db61aa4c2a348a257bd0a
- Group: Sports
- Stream: https://streams2.sofast.tv/sofastplayout/WiseM3U8_1/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.094s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TSN 1
- EXTINF: #EXTINF:-1 tvg-id="576e5655-01d2-442f-b311-7c826d48fb7d" tvg-name="TSN 1" tvg-logo="https://s3.aynaott.com/storage/59fe7ff434fed04ecec29b4d737ebc95" group-title="Sports",TSN 1
- tvg-name: TSN 1
- tvg-id: 576e5655-01d2-442f-b311-7c826d48fb7d
- Logo: https://s3.aynaott.com/storage/59fe7ff434fed04ecec29b4d737ebc95
- Group: Sports
- Stream: https://tvsen7.aynaott.com/tsn1/index.m3u8?e=1784102517&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=875a4be5959340b6ce790a1dcac84130
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## TSN 2
- EXTINF: #EXTINF:-1 tvg-id="32d28b2c-aded-481d-833b-cee57cecfc93" tvg-name="TSN 2" tvg-logo="https://s3.aynaott.com/storage/17642cb60c2af7fc36ca1e08cc54fdae" group-title="Sports",TSN 2
- tvg-name: TSN 2
- tvg-id: 32d28b2c-aded-481d-833b-cee57cecfc93
- Logo: https://s3.aynaott.com/storage/17642cb60c2af7fc36ca1e08cc54fdae
- Group: Sports
- Stream: https://tvsen7.aynaott.com/tsn2/index.m3u8?e=1784102518&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=7cba9240a1b91322266a3f7c57824bb3
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## TSN 3
- EXTINF: #EXTINF:-1 tvg-id="9d3a1097-c171-4aee-99ad-e76c0c4a4c75" tvg-name="TSN 3" tvg-logo="https://s3.aynaott.com/storage/1cb10107a47db353e35ad78d3160eda7" group-title="Sports",TSN 3
- tvg-name: TSN 3
- tvg-id: 9d3a1097-c171-4aee-99ad-e76c0c4a4c75
- Logo: https://s3.aynaott.com/storage/1cb10107a47db353e35ad78d3160eda7
- Group: Sports
- Stream: https://tvsen7.aynaott.com/tsn3/index.m3u8?e=1784102519&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=7198307d4f6898a7cd02e15c336fa0ae
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Xtrem Sports
- EXTINF: #EXTINF:-1 tvg-id="538b24c3-9493-44d5-be7c-482b51734f2c" tvg-name="Xtrem Sports" tvg-logo="https://s3.aynaott.com/storage/e1749cf3040f11c63e722c941f213927" group-title="Sports",Xtrem Sports
- tvg-name: Xtrem Sports
- tvg-id: 538b24c3-9493-44d5-be7c-482b51734f2c
- Logo: https://s3.aynaott.com/storage/e1749cf3040f11c63e722c941f213927
- Group: Sports
- Stream: https://streams2.sofast.tv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/e0b81a5c-6ab5-48cd-aaa9-f82de4ab5bf9/manifest.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.069s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Golf Channel
- EXTINF: #EXTINF:-1 tvg-id="9954b40b-67df-4cd9-9303-e02d713ad0a0" tvg-name="Golf Channel" tvg-logo="https://s3.aynaott.com/storage/edb73991516696dfd53efbd32d80ca58" group-title="Sports",Golf Channel
- tvg-name: Golf Channel
- tvg-id: 9954b40b-67df-4cd9-9303-e02d713ad0a0
- Logo: https://s3.aynaott.com/storage/edb73991516696dfd53efbd32d80ca58
- Group: Sports
- Stream: https://tvsen6.aynaott.com/golfchannel/index.m3u8?e=1784102520&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=b1b12d40a9966b3fbfc1653626e09f42
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## WOF 1
- EXTINF: #EXTINF:-1 tvg-id="d2152bbb-64e0-4822-826b-60853ca1d056" tvg-name="WOF 1" tvg-logo="https://s3.aynaott.com/storage/1a580ee2636a0c4761e623bc131ba7a6" group-title="Sports",WOF 1
- tvg-name: WOF 1
- tvg-id: d2152bbb-64e0-4822-826b-60853ca1d056
- Logo: https://s3.aynaott.com/storage/1a580ee2636a0c4761e623bc131ba7a6
- Group: Sports
- Stream: https://mainstreammedia-worldoffreesportsintl-rakuten.amagi.tv/hls/amagi_hls_data_rakutenAA-mainstreammediafreesportsintl-rakuten/CDN/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.361s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NFL Network
- EXTINF: #EXTINF:-1 tvg-id="94069990-c00c-401a-af81-169ed39d1cb4" tvg-name="NFL Network" tvg-logo="https://s3.aynaott.com/storage/79f1ee920d6931a767ae0030e1c7c12b" group-title="Sports",NFL Network
- tvg-name: NFL Network
- tvg-id: 94069990-c00c-401a-af81-169ed39d1cb4
- Logo: https://s3.aynaott.com/storage/79f1ee920d6931a767ae0030e1c7c12b
- Group: Sports
- Stream: https://tvsen6.aynaott.com/nfl/index.m3u8?e=1784102521&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=b788fb69852f06155761f8a22c9676c4
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Talk Sport
- EXTINF: #EXTINF:-1 tvg-id="6e70514c-5f8e-483b-8c97-3c971b558a74" tvg-name="Talk Sport" tvg-logo="https://s3.aynaott.com/storage/5128cd32518d5a9ba7a37e21947fd8fd" group-title="Sports",Talk Sport
- tvg-name: Talk Sport
- tvg-id: 6e70514c-5f8e-483b-8c97-3c971b558a74
- Logo: https://s3.aynaott.com/storage/5128cd32518d5a9ba7a37e21947fd8fd
- Group: Sports
- Stream: https://tvsen6.aynaott.com/talkSPORT/index.m3u8?e=1784102522&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=a3506be66a1595e3d3572c6fc3547dc7
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## KTV Sport Plus
- EXTINF: #EXTINF:-1 tvg-id="3167764d-9154-4dda-a0cc-713ca5dee5d3" tvg-name="KTV Sport Plus" tvg-logo="https://s3.aynaott.com/storage/b54495ee3cdd53ddaa19d1f98120f488" group-title="Sports",KTV Sport Plus
- tvg-name: KTV Sport Plus
- tvg-id: 3167764d-9154-4dda-a0cc-713ca5dee5d3
- Logo: https://s3.aynaott.com/storage/b54495ee3cdd53ddaa19d1f98120f488
- Group: Sports
- Stream: https://kwtsplta.cdn.mangomolo.com/spl/smil:spl.stream.smil/chunklist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Marquee Sports Network
- EXTINF: #EXTINF:-1 tvg-id="d774d6a3-906e-42b4-b21a-9090b533a1b1" tvg-name="Marquee Sports Network" tvg-logo="https://s3.aynaott.com/storage/66bdaa21aba96de6d32a3515715f7502" group-title="Sports",Marquee Sports Network
- tvg-name: Marquee Sports Network
- tvg-id: d774d6a3-906e-42b4-b21a-9090b533a1b1
- Logo: https://s3.aynaott.com/storage/66bdaa21aba96de6d32a3515715f7502
- Group: Sports
- Stream: https://tvsen6.aynaott.com/MarqueeSportsNetwork/index.m3u8?e=1784102523&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=93bce8c31c0b8ab66f85c4aa716baae0
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## More Then Sports TV
- EXTINF: #EXTINF:-1 tvg-id="0e1fb643-581b-40c5-bb62-1277a6a75ebf" tvg-name="More Then Sports TV" tvg-logo="https://s3.aynaott.com/storage/39174e32d4f8d29a95c881637fe1ecdb" group-title="Sports",More Then Sports TV
- tvg-name: More Then Sports TV
- tvg-id: 0e1fb643-581b-40c5-bb62-1277a6a75ebf
- Logo: https://s3.aynaott.com/storage/39174e32d4f8d29a95c881637fe1ecdb
- Group: Sports
- Stream: https://mts1.iptv-playoutcenter.de/mts/mts-web/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.053s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## DD Sports
- EXTINF: #EXTINF:-1 tvg-id="3b238911-d385-406a-b936-07550f30a4f3" tvg-name="DD Sports" tvg-logo="https://s3.aynaott.com/storage/188500190395c4de0e506d518925dcc4" group-title="Sports",DD Sports
- tvg-name: DD Sports
- tvg-id: 3b238911-d385-406a-b936-07550f30a4f3
- Logo: https://s3.aynaott.com/storage/188500190395c4de0e506d518925dcc4
- Group: Sports
- Stream: https://cdn-6.pishow.tv/live/13/master.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Bahrain Sports 1
- EXTINF: #EXTINF:-1 tvg-id="6d75259a-cecb-4905-8146-358ec6938c62" tvg-name="Bahrain Sports 1" tvg-logo="https://s3.aynaott.com/storage/f55bea3263be1af187fe1122e4f44142" group-title="Sports",Bahrain Sports 1
- tvg-name: Bahrain Sports 1
- tvg-id: 6d75259a-cecb-4905-8146-358ec6938c62
- Logo: https://s3.aynaott.com/storage/f55bea3263be1af187fe1122e4f44142
- Group: Sports
- Stream: https://5c7b683162943.streamlock.net/live/ngrp:sportsone_all/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.443s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Oman Sports TV
- EXTINF: #EXTINF:-1 tvg-id="0d69c371-f79e-40f8-8952-01be9e9cdb03" tvg-name="Oman Sports TV" tvg-logo="https://s3.aynaott.com/storage/33f87783637fc95fdb8837ba9344c9e9" group-title="Sports",Oman Sports TV
- tvg-name: Oman Sports TV
- tvg-id: 0d69c371-f79e-40f8-8952-01be9e9cdb03
- Logo: https://s3.aynaott.com/storage/33f87783637fc95fdb8837ba9344c9e9
- Group: Sports
- Stream: https://partneta.cdn.mgmlcdn.com/omsport/smil:omsport.stream.smil/chunklist.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.056s
- Probe results: InvalidURL, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## speed sports 1
- EXTINF: #EXTINF:-1 tvg-id="3f01188b-bba8-44ed-a75a-2662c108450c" tvg-name="speed sports 1" tvg-logo="https://s3.aynaott.com/storage/06f5b193bfa4d31310ee934eb3c2222e" group-title="Sports",speed sports 1
- tvg-name: speed sports 1
- tvg-id: 3f01188b-bba8-44ed-a75a-2662c108450c
- Logo: https://s3.aynaott.com/storage/06f5b193bfa4d31310ee934eb3c2222e
- Group: Sports
- Stream: https://linear-599.frequency.stream/dist/stirr/599/hls/master/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.211s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sports Fishing TV
- EXTINF: #EXTINF:-1 tvg-id="33386cf6-4275-4e8a-93f8-a530f0db1e45" tvg-name="Sports Fishing TV" tvg-logo="https://s3.aynaott.com/storage/fede32688e783945fed0473f3b0daf23" group-title="Sports",Sports Fishing TV
- tvg-name: Sports Fishing TV
- tvg-id: 33386cf6-4275-4e8a-93f8-a530f0db1e45
- Logo: https://s3.aynaott.com/storage/fede32688e783945fed0473f3b0daf23
- Group: Sports
- Stream: https://streams2.sofast.tv/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/eea68b79-bfe2-451e-a227-d637a5b9548a/manifest.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.065s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Espn
- EXTINF: #EXTINF:-1 tvg-id="e263cd7f-45e9-4bc6-a350-bf968eb51b14" tvg-name="Espn" tvg-logo="https://s3.aynaott.com/storage/b46df1959322aa48d270a6b163234c76" group-title="Sports",Espn
- tvg-name: Espn
- tvg-id: e263cd7f-45e9-4bc6-a350-bf968eb51b14
- Logo: https://s3.aynaott.com/storage/b46df1959322aa48d270a6b163234c76
- Group: Sports
- Stream: https://tvsen5.aynaott.com/espn/index.m3u8?e=1784102528&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=d701f3665e12964090ddd656a9a89c29
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Bleav Football
- EXTINF: #EXTINF:-1 tvg-id="909428fa-8473-43b2-aad5-23cf86b0d829" tvg-name="Bleav Football" tvg-logo="https://s3.aynaott.com/storage/030ec528e912afb9a2ec3b4c5167a928" group-title="Sports",Bleav Football
- tvg-name: Bleav Football
- tvg-id: 909428fa-8473-43b2-aad5-23cf86b0d829
- Logo: https://s3.aynaott.com/storage/030ec528e912afb9a2ec3b4c5167a928
- Group: Sports
- Stream: https://linear-493.frequency.stream/dist/glewedtv/493/hls/master/playlist.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Cricket Gold
- EXTINF: #EXTINF:-1 tvg-id="7747ecdd-ba30-4737-a600-54fdcdbcfebd" tvg-name="Cricket Gold" tvg-logo="https://s3.aynaott.com/storage/7d20b575edc4e4b5276faa8c246e72a4" group-title="Sports",Cricket Gold
- tvg-name: Cricket Gold
- tvg-id: 7747ecdd-ba30-4737-a600-54fdcdbcfebd
- Logo: https://s3.aynaott.com/storage/7d20b575edc4e4b5276faa8c246e72a4
- Group: Sports
- Stream: https://tvsen6.aynaott.com/M2W2UR49dmeKbZnmdRzN/index.m3u8?e=1784102529&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=ae32567acc583949116a1ea5f4410044
- Tier: WEAK (2/3 passed)
- Average latency: 0.546s
- Probe results: http_404, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## BT Sports 2
- EXTINF: #EXTINF:-1 tvg-id="10bb1341-2aa8-4be2-8a25-76a75f5a3ee7" tvg-name="BT Sports 2" tvg-logo="https://s3.aynaott.com/storage/0b6e5ad3267e5a5897abbe8f3be7b78a" group-title="Sports",BT Sports 2
- tvg-name: BT Sports 2
- tvg-id: 10bb1341-2aa8-4be2-8a25-76a75f5a3ee7
- Logo: https://s3.aynaott.com/storage/0b6e5ad3267e5a5897abbe8f3be7b78a
- Group: Sports
- Stream: https://tvsen6.aynaott.com/btSport2/index.m3u8?e=1784102530&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=de4c666535fcd6f7a743880c028ac891
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Jamuna TV
- EXTINF: #EXTINF:-1 tvg-id="8a1ff003-7cd5-4d75-8245-fa8aa3cdc6aa" tvg-name="Jamuna TV" tvg-logo="https://s3.aynaott.com/storage/aac6488b68844e5756ab46eb79659de8" group-title="News",Jamuna TV
- tvg-name: Jamuna TV
- tvg-id: 8a1ff003-7cd5-4d75-8245-fa8aa3cdc6aa
- Logo: https://s3.aynaott.com/storage/aac6488b68844e5756ab46eb79659de8
- Group: News
- Stream: https://tvsen6.aynaott.com/KGdZEdA7qQ43dmPkgk1j/index.m3u8?e=1784102531&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=d17e86aa2e6745043e84e0547d4fb69a
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / curated_exact_channel_identity
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## BTV News
- EXTINF: #EXTINF:-1 tvg-id="c6cbbb28-702d-4788-a59d-569decd67367" tvg-name="BTV News" tvg-logo="https://s3.aynaott.com/storage/35ae3e7750a053925a0a1732e219dc7a" group-title="News",BTV News
- tvg-name: BTV News
- tvg-id: c6cbbb28-702d-4788-a59d-569decd67367
- Logo: https://s3.aynaott.com/storage/35ae3e7750a053925a0a1732e219dc7a
- Group: News
- Stream: https://tvsen6.aynaott.com/tV8mB2zP7rX4kL1w/index.m3u8?e=1784102532&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=20448821bed8f397806d492c1b39da46
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Ekattor TV
- EXTINF: #EXTINF:-1 tvg-id="1a7a1365-ae2c-470f-9fb2-25c6e83bb108" tvg-name="Ekattor TV" tvg-logo="https://s3.aynaott.com/storage/d91767995b2f2a54852c92bbbc20daa7" group-title="News",Ekattor TV
- tvg-name: Ekattor TV
- tvg-id: 1a7a1365-ae2c-470f-9fb2-25c6e83bb108
- Logo: https://s3.aynaott.com/storage/d91767995b2f2a54852c92bbbc20daa7
- Group: News
- Stream: https://tvsen6.aynaott.com/EWDrV5QskgarZEUBb3pU/index.m3u8?e=1784102532&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=3b9afdda2bd5332e8f49ed7dfa321a06
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / curated_exact_channel_identity
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Star News
- EXTINF: #EXTINF:-1 tvg-id="4d584583-f231-4b37-b634-0f92046da57b" tvg-name="Star News" tvg-logo="https://s3.aynaott.com/storage/b3564688d9964a0da7cee6174fda39ef" group-title="News",Star News
- tvg-name: Star News
- tvg-id: 4d584583-f231-4b37-b634-0f92046da57b
- Logo: https://s3.aynaott.com/storage/b3564688d9964a0da7cee6174fda39ef
- Group: News
- Stream: https://owrcovcrpy.gpcdn.net/bpk-tv/1710/output/1701.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## News 24 BD
- EXTINF: #EXTINF:-1 tvg-id="2b1a4340-2557-4d57-b77c-657bb30ce0c8" tvg-name="News 24 BD" tvg-logo="https://s3.aynaott.com/storage/7c002f22c02096b0d1ba833ae9ea6d5b" group-title="News",News 24 BD
- tvg-name: News 24 BD
- tvg-id: 2b1a4340-2557-4d57-b77c-657bb30ce0c8
- Logo: https://s3.aynaott.com/storage/7c002f22c02096b0d1ba833ae9ea6d5b
- Group: News
- Stream: https://tvsen6.aynaott.com/cdgr3tw6WoG7JyRnLbi0/index.m3u8?e=1784102534&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=ff40b53535a0e90b724ac25ff41c590c
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Channel 24
- EXTINF: #EXTINF:-1 tvg-id="89247cb9-3c3e-465c-bbc7-d444b0d65424" tvg-name="Channel 24" tvg-logo="https://s3.aynaott.com/storage/129b0d0a02566999a0c164cd7d506e55" group-title="News",Channel 24
- tvg-name: Channel 24
- tvg-id: 89247cb9-3c3e-465c-bbc7-d444b0d65424
- Logo: https://s3.aynaott.com/storage/129b0d0a02566999a0c164cd7d506e55
- Group: News
- Stream: https://tvsen6.aynaott.com/YrVDF8gu/index.m3u8?e=1784102534&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=af07191085f18faa873302c2d8cdff28
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## DBC News
- EXTINF: #EXTINF:-1 tvg-id="0875f2c8-2043-499b-9472-2872412a6340" tvg-name="DBC News" tvg-logo="https://s3.aynaott.com/storage/2c5a73ac3f9772a9cb2d18df1b152545" group-title="News",DBC News
- tvg-name: DBC News
- tvg-id: 0875f2c8-2043-499b-9472-2872412a6340
- Logo: https://s3.aynaott.com/storage/2c5a73ac3f9772a9cb2d18df1b152545
- Group: News
- Stream: https://tvsen6.aynaott.com/pF66Tkz0qFwP2aMMqHyt/index.m3u8?e=1784102535&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=d1848b7fd84cef719a89b61f0f5704ee
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Independent TV
- EXTINF: #EXTINF:-1 tvg-id="22f28ae5-8c15-4904-b9f6-70bbd94cbc43" tvg-name="Independent TV" tvg-logo="https://s3.aynaott.com/storage/6653326503fcade746d87881d5c99697" group-title="News",Independent TV
- tvg-name: Independent TV
- tvg-id: 22f28ae5-8c15-4904-b9f6-70bbd94cbc43
- Logo: https://s3.aynaott.com/storage/6653326503fcade746d87881d5c99697
- Group: News
- Stream: https://tvsen6.aynaott.com/Wef2Vj67njeYGDqQNFB9/index.m3u8?e=1784102536&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=faa76e200f238010e464d45a3135f138
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / curated_exact_channel_identity
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## BBC News
- EXTINF: #EXTINF:-1 tvg-id="0268cee6-b897-415e-97bc-116c0f799fc2" tvg-name="BBC News" tvg-logo="https://s3.aynaott.com/storage/7a20437e5660324c20cf8251ccb7a697" group-title="News",BBC News
- tvg-name: BBC News
- tvg-id: 0268cee6-b897-415e-97bc-116c0f799fc2
- Logo: https://s3.aynaott.com/storage/7a20437e5660324c20cf8251ccb7a697
- Group: News
- Stream: https://tvsen6.aynaott.com/bbcnews/index.m3u8?e=1784102536&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=5e9078a7846dc502cd318c96824709e2
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: UK / MEDIUM / curated_exact_channel_identity
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## CNN
- EXTINF: #EXTINF:-1 tvg-id="2be13775-7176-4b90-98d7-04c90ffe3b5a" tvg-name="CNN" tvg-logo="https://s3.aynaott.com/storage/e0b6da4715f468eb39591911a0597546" group-title="News",CNN
- tvg-name: CNN
- tvg-id: 2be13775-7176-4b90-98d7-04c90ffe3b5a
- Logo: https://s3.aynaott.com/storage/e0b6da4715f468eb39591911a0597546
- Group: News
- Stream: https://tvsen6.aynaott.com/cnn/index.m3u8?e=1784102537&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=3d319d99045811bace569a7cc2885eb3
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## DW News
- EXTINF: #EXTINF:-1 tvg-id="4f059328-a08e-41c0-aa0e-fb11eb69da7e" tvg-name="DW News" tvg-logo="https://s3.aynaott.com/storage/0ce159bdea29fce7e3e85d12bc8a10c5" group-title="News",DW News
- tvg-name: DW News
- tvg-id: 4f059328-a08e-41c0-aa0e-fb11eb69da7e
- Logo: https://s3.aynaott.com/storage/0ce159bdea29fce7e3e85d12bc8a10c5
- Group: News
- Stream: https://dwamdstream102.akamaized.net/hls/live/2015525/dwstream102/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.046s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## AlJazeera
- EXTINF: #EXTINF:-1 tvg-id="cb26514c-8cfb-4224-80e5-62a778c1a006" tvg-name="AlJazeera" tvg-logo="https://s3.aynaott.com/storage/5d707a103f48d8f9f1634f1b70e2ecdf" group-title="News",AlJazeera
- tvg-name: AlJazeera
- tvg-id: cb26514c-8cfb-4224-80e5-62a778c1a006
- Logo: https://s3.aynaott.com/storage/5d707a103f48d8f9f1634f1b70e2ecdf
- Group: News
- Stream: https://tvsen6.aynaott.com/euNaV2R5/index.m3u8?e=1784102538&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=889140eadf3be89eae9410f2da1b32c5
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Bloomberg TV
- EXTINF: #EXTINF:-1 tvg-id="4ca61a59-e0e2-4566-94fb-055ef46dac9e" tvg-name="Bloomberg TV" tvg-logo="https://s3.aynaott.com/storage/253dcc8b5951160d6aa26bc5ac65ddb8" group-title="News",Bloomberg TV
- tvg-name: Bloomberg TV
- tvg-id: 4ca61a59-e0e2-4566-94fb-055ef46dac9e
- Logo: https://s3.aynaott.com/storage/253dcc8b5951160d6aa26bc5ac65ddb8
- Group: News
- Stream: https://tvsen6.aynaott.com/bloombergtv/index.m3u8?e=1784102539&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=f3fc3aaf7592e99b0e130d2c47373099
- Tier: STRONG (3/3 passed)
- Average latency: 0.817s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## CNBC TV
- EXTINF: #EXTINF:-1 tvg-id="eff32f41-b72d-456c-89e1-cf86a097202a" tvg-name="CNBC TV" tvg-logo="https://s3.aynaott.com/storage/16a213d06e7362d97cb6085e70c9b5a2" group-title="News",CNBC TV
- tvg-name: CNBC TV
- tvg-id: eff32f41-b72d-456c-89e1-cf86a097202a
- Logo: https://s3.aynaott.com/storage/16a213d06e7362d97cb6085e70c9b5a2
- Group: News
- Stream: https://tvsen6.aynaott.com/cnbc/index.m3u8?e=1784102539&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=79af8268c0330df2560ca626432a0d66
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## CP 24
- EXTINF: #EXTINF:-1 tvg-id="398702be-6ac4-4878-90bb-ada4a7d56d21" tvg-name="CP 24" tvg-logo="https://s3.aynaott.com/storage/9f391e512f41bec54b163b83667da453" group-title="News",CP 24
- tvg-name: CP 24
- tvg-id: 398702be-6ac4-4878-90bb-ada4a7d56d21
- Logo: https://s3.aynaott.com/storage/9f391e512f41bec54b163b83667da453
- Group: News
- Stream: https://tvsen6.aynaott.com/cp24/index.m3u8?e=1784102540&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=1d0fe8aec5413766c44876cc752f4900
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## MSNBC News
- EXTINF: #EXTINF:-1 tvg-id="df14a727-6c91-4c8f-ba9f-2ae527ce27dd" tvg-name="MSNBC News" tvg-logo="https://s3.aynaott.com/storage/9a9ca715640d3dc227a0a74750ab17f2" group-title="News",MSNBC News
- tvg-name: MSNBC News
- tvg-id: df14a727-6c91-4c8f-ba9f-2ae527ce27dd
- Logo: https://s3.aynaott.com/storage/9a9ca715640d3dc227a0a74750ab17f2
- Group: News
- Stream: https://tvsen6.aynaott.com/msnbc/index.m3u8?e=1784102541&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=68093cc976c69de22a5f01b8034edf41
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## ABC News
- EXTINF: #EXTINF:-1 tvg-id="50e2fe7f-fa1d-40ee-b37d-c19a992ed97c" tvg-name="ABC News" tvg-logo="https://s3.aynaott.com/storage/065af1ce1aa68d9d96c27050a8125413" group-title="News",ABC News
- tvg-name: ABC News
- tvg-id: 50e2fe7f-fa1d-40ee-b37d-c19a992ed97c
- Logo: https://s3.aynaott.com/storage/065af1ce1aa68d9d96c27050a8125413
- Group: News
- Stream: https://tvsen6.aynaott.com/AbcNews/index.m3u8?e=1784102541&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=52b8ba78cc6aa66f187f91e92fe8f52c
- Tier: WEAK (2/3 passed)
- Average latency: 0.541s
- Probe results: hls_manifest_child_and_segment_pass, http_404, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ABC 7 Bay
- EXTINF: #EXTINF:-1 tvg-id="63b750d3-73e9-4e8a-b04b-6c79bbcd4f13" tvg-name="ABC 7 Bay" tvg-logo="https://s3.aynaott.com/storage/b28173a251bda1357f9884ca7eef7b89" group-title="News",ABC 7 Bay
- tvg-name: ABC 7 Bay
- tvg-id: 63b750d3-73e9-4e8a-b04b-6c79bbcd4f13
- Logo: https://s3.aynaott.com/storage/b28173a251bda1357f9884ca7eef7b89
- Group: News
- Stream: https://content.uplynk.com/channel/ext/4413701bf5a1488db55b767f8ae9d4fa/kgo_24x7_news.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Sky News
- EXTINF: #EXTINF:-1 tvg-id="aab9a12d-b5a5-4028-8c92-94ea9d302f4e" tvg-name="Sky News" tvg-logo="https://s3.aynaott.com/storage/69d8281f965475f3293a3e30de8c0ccb" group-title="News",Sky News
- tvg-name: Sky News
- tvg-id: aab9a12d-b5a5-4028-8c92-94ea9d302f4e
- Logo: https://s3.aynaott.com/storage/69d8281f965475f3293a3e30de8c0ccb
- Group: News
- Stream: https://tvsen5.aynaott.com/skynews/index.m3u8?e=1784102543&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=adcd9273f21cb19a982ad314a5367a29
- Tier: STRONG (3/3 passed)
- Average latency: 0.818s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: UK / MEDIUM / curated_exact_channel_identity
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## LIFE TIME
- EXTINF: #EXTINF:-1 tvg-id="393d86c3-5518-4f70-94f1-af2f388d9181" tvg-name="LIFE TIME" tvg-logo="https://s3.aynaott.com/storage/90258e6758834a12979d27097bee04a7" group-title="News",LIFE TIME
- tvg-name: LIFE TIME
- tvg-id: 393d86c3-5518-4f70-94f1-af2f388d9181
- Logo: https://s3.aynaott.com/storage/90258e6758834a12979d27097bee04a7
- Group: News
- Stream: https://tvsen7.aynaott.com/lifetime/index.m3u8?e=1784102543&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=337f2f905c6a6c7884636d4b7919562d
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## BEK TV News
- EXTINF: #EXTINF:-1 tvg-id="140905b7-dfdf-4e51-aaf5-6fd132773fbe" tvg-name="BEK TV News" tvg-logo="https://s3.aynaott.com/storage/4eaf83274ee309489b535852b1780ad2" group-title="News",BEK TV News
- tvg-name: BEK TV News
- tvg-id: 140905b7-dfdf-4e51-aaf5-6fd132773fbe
- Logo: https://s3.aynaott.com/storage/4eaf83274ee309489b535852b1780ad2
- Group: News
- Stream: https://cdn3.wowza.com/5/ZWQ1K2NYTmpFbGsr/BEK-WOWZA-1/smil:BEKPRIMEeast.smil/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_421, http_421, http_421
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## NHK World
- EXTINF: #EXTINF:-1 tvg-id="369ffecf-00a9-49a9-864d-a8f45c7ef6db" tvg-name="NHK World" tvg-logo="https://s3.aynaott.com/storage/d969a37a7e1bbd49449ae092d34f0549" group-title="News",NHK World
- tvg-name: NHK World
- tvg-id: 369ffecf-00a9-49a9-864d-a8f45c7ef6db
- Logo: https://s3.aynaott.com/storage/d969a37a7e1bbd49449ae092d34f0549
- Group: News
- Stream: https://tvsen6.aynaott.com/xfJ3PuYS/index.m3u8?e=1784102545&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=dbc117649b51bf27bb2048647c01a038
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Fox 5
- EXTINF: #EXTINF:-1 tvg-id="442d91ee-46f3-4dc7-bbde-05f6775e9e6f" tvg-name="Fox 5" tvg-logo="https://s3.aynaott.com/storage/4f6486854be670f7458ab60d0402ee42" group-title="News",Fox 5
- tvg-name: Fox 5
- tvg-id: 442d91ee-46f3-4dc7-bbde-05f6775e9e6f
- Logo: https://s3.aynaott.com/storage/4f6486854be670f7458ab60d0402ee42
- Group: News
- Stream: https://tvsen6.aynaott.com/fox5/index.m3u8?e=1784102545&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=664911dcae498c56f125594ce7372f6f
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Fox business
- EXTINF: #EXTINF:-1 tvg-id="6be81470-eb86-4df1-9726-a95396a293d0" tvg-name="Fox business" tvg-logo="https://s3.aynaott.com/storage/20e4602dd584784607e5eff3963cdde6" group-title="News",Fox business
- tvg-name: Fox business
- tvg-id: 6be81470-eb86-4df1-9726-a95396a293d0
- Logo: https://s3.aynaott.com/storage/20e4602dd584784607e5eff3963cdde6
- Group: News
- Stream: https://tvsen6.aynaott.com/foxbusiness/index.m3u8?e=1784102546&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=cac9ac4bc54a6e48978f2fae429de506
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Fox Weather
- EXTINF: #EXTINF:-1 tvg-id="8b15f84b-674b-420e-843a-47c71d0c15e2" tvg-name="Fox Weather " tvg-logo="https://s3.aynaott.com/storage/6dd20ecde19ea3f6b6cf6c040701973e" group-title="News",Fox Weather
- tvg-name: Fox Weather 
- tvg-id: 8b15f84b-674b-420e-843a-47c71d0c15e2
- Logo: https://s3.aynaott.com/storage/6dd20ecde19ea3f6b6cf6c040701973e
- Group: News
- Stream: https://247wlive.foxweather.com/stream/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.116s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TRT World
- EXTINF: #EXTINF:-1 tvg-id="3ef6eb8b-32f9-4775-85a6-2ccc4b15d658" tvg-name="TRT World" tvg-logo="https://s3.aynaott.com/storage/f63d4aad95532175f7f44be439f74111" group-title="News",TRT World
- tvg-name: TRT World
- tvg-id: 3ef6eb8b-32f9-4775-85a6-2ccc4b15d658
- Logo: https://s3.aynaott.com/storage/f63d4aad95532175f7f44be439f74111
- Group: News
- Stream: https://tv-trtworld.medya.trt.com.tr/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.147s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ABN
- EXTINF: #EXTINF:-1 tvg-id="9b638e91-1eaa-4f60-8d7a-13268a62bd39" tvg-name="ABN " tvg-logo="https://s3.aynaott.com/storage/9882913a8d68aa99c0501b64749d6320" group-title="News",ABN
- tvg-name: ABN 
- tvg-id: 9b638e91-1eaa-4f60-8d7a-13268a62bd39
- Logo: https://s3.aynaott.com/storage/9882913a8d68aa99c0501b64749d6320
- Group: News
- Stream: https://mediaserver.abnvideos.com/streams/abnurdu.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_400, http_400, http_400
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Wion
- EXTINF: #EXTINF:-1 tvg-id="6b66f133-9d9b-44c6-870a-8441c8b99fe1" tvg-name="Wion" tvg-logo="https://s3.aynaott.com/storage/671cfb22f8d0362ae01403b6e748f2e2" group-title="News",Wion
- tvg-name: Wion
- tvg-id: 6b66f133-9d9b-44c6-870a-8441c8b99fe1
- Logo: https://s3.aynaott.com/storage/671cfb22f8d0362ae01403b6e748f2e2
- Group: News
- Stream: https://d7x8z4yuq42qn.cloudfront.net/index_7.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.265s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## WEATHER CHANNEL
- EXTINF: #EXTINF:-1 tvg-id="acc7957a-b9c4-482a-8639-154bdd7eada1" tvg-name="WEATHER CHANNEL" tvg-logo="https://s3.aynaott.com/storage/67e08c23033802b4443baf81d1b048bf" group-title="News",WEATHER CHANNEL
- tvg-name: WEATHER CHANNEL
- tvg-id: acc7957a-b9c4-482a-8639-154bdd7eada1
- Logo: https://s3.aynaott.com/storage/67e08c23033802b4443baf81d1b048bf
- Group: News
- Stream: https://tvsen6.aynaott.com/TheWeatherChannel/index.m3u8?e=1784102549&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=c4aa612a94336a51a339dd5c52d6242d
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## AccuWeather
- EXTINF: #EXTINF:-1 tvg-id="4e74c2fe-7685-4716-8cfc-ff742280f904" tvg-name="AccuWeather" tvg-logo="https://s3.aynaott.com/storage/21992f5e8529a9d2a94b6edf917dbd8f" group-title="News",AccuWeather
- tvg-name: AccuWeather
- tvg-id: 4e74c2fe-7685-4716-8cfc-ff742280f904
- Logo: https://s3.aynaott.com/storage/21992f5e8529a9d2a94b6edf917dbd8f
- Group: News
- Stream: https://cdn-ue1-prod.tsv2.amagi.tv/linear/amg00684-accuweather-accuweather-plex/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.265s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sky News Weather
- EXTINF: #EXTINF:-1 tvg-id="84600ec5-52b8-45fc-824a-3e3b4f7c9355" tvg-name="Sky News Weather" tvg-logo="https://s3.aynaott.com/storage/78b7ab973209ec06346cf8acfd8544cd" group-title="News",Sky News Weather
- tvg-name: Sky News Weather
- tvg-id: 84600ec5-52b8-45fc-824a-3e3b4f7c9355
- Logo: https://s3.aynaott.com/storage/78b7ab973209ec06346cf8acfd8544cd
- Group: News
- Stream: https://distro001-gb-hls1-prd.delivery.skycdp.com/easel_cdn/ngrp:weather_loop.stream_all/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.085s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Weather SPY
- EXTINF: #EXTINF:-1 tvg-id="213a56e4-886c-44b1-8d72-2f8b9957376b" tvg-name="Weather SPY" tvg-logo="https://s3.aynaott.com/storage/b0bdea4df810e2d46f689cbb6c990c91" group-title="News",Weather SPY
- tvg-name: Weather SPY
- tvg-id: 213a56e4-886c-44b1-8d72-2f8b9957376b
- Logo: https://s3.aynaott.com/storage/b0bdea4df810e2d46f689cbb6c990c91
- Group: News
- Stream: https://jukin-weatherspy-2-in.samsung.wurl.tv/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.084s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TIME TV USA
- EXTINF: #EXTINF:-1 tvg-id="9fe49249-fae7-402d-b5b1-6710691bbcf6" tvg-name="TIME TV USA" tvg-logo="https://s3.aynaott.com/storage/111bfd01fb43770e925ca9cf16663f56" group-title="News",TIME TV USA
- tvg-name: TIME TV USA
- tvg-id: 9fe49249-fae7-402d-b5b1-6710691bbcf6
- Logo: https://s3.aynaott.com/storage/111bfd01fb43770e925ca9cf16663f56
- Group: News
- Stream: https://tvsen7.aynaott.com/eQbvBDhUkVuCovH2bT66/index.m3u8?e=1784102551&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=0bd05d2925ab60f042d2623d5acb29de
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Iran Press
- EXTINF: #EXTINF:-1 tvg-id="409a9d23-2206-4e2a-840c-1702571f3d38" tvg-name="Iran Press" tvg-logo="https://s3.aynaott.com/storage/201491b7327fffb27d78f800dd9f42d2" group-title="News",Iran Press
- tvg-name: Iran Press
- tvg-id: 409a9d23-2206-4e2a-840c-1702571f3d38
- Logo: https://s3.aynaott.com/storage/201491b7327fffb27d78f800dd9f42d2
- Group: News
- Stream: https://live.presstv.ir/hls/presstv_5_482/index.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Awaaz India
- EXTINF: #EXTINF:-1 tvg-id="9e68af86-7f32-40ba-8d0f-f12276f8e206" tvg-name="Awaaz India" tvg-logo="https://s3.aynaott.com/storage/6f17785db48e7b5fb68b7d441ad3ad10" group-title="News",Awaaz India
- tvg-name: Awaaz India
- tvg-id: 9e68af86-7f32-40ba-8d0f-f12276f8e206
- Logo: https://s3.aynaott.com/storage/6f17785db48e7b5fb68b7d441ad3ad10
- Group: News
- Stream: http://awaazindia.livebox.co.in/AwaazIndaTVhls/Live.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.475s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Republic TV Bharat
- EXTINF: #EXTINF:-1 tvg-id="8377452f-fbc7-4780-8bd2-6db42ac285c0" tvg-name="Republic TV Bharat" tvg-logo="https://s3.aynaott.com/storage/947715e0a22f16ac21805073ce6eb0b6" group-title="News",Republic TV Bharat
- tvg-name: Republic TV Bharat
- tvg-id: 8377452f-fbc7-4780-8bd2-6db42ac285c0
- Logo: https://s3.aynaott.com/storage/947715e0a22f16ac21805073ce6eb0b6
- Group: News
- Stream: https://tvsen6.aynaott.com/faGd3tuq/index.m3u8?e=1784102553&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=8133079644fb0609090a409e519aaa73
- Tier: STRONG (3/3 passed)
- Average latency: 0.812s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Hindi Khabar
- EXTINF: #EXTINF:-1 tvg-id="963a3050-6e3b-4de0-a945-bf075677b685" tvg-name="Hindi Khabar" tvg-logo="https://s3.aynaott.com/storage/d3943796d7fe5962ca5385b656682b1a" group-title="News",Hindi Khabar
- tvg-name: Hindi Khabar
- tvg-id: 963a3050-6e3b-4de0-a945-bf075677b685
- Logo: https://s3.aynaott.com/storage/d3943796d7fe5962ca5385b656682b1a
- Group: News
- Stream: https://tvsen7.aynaott.com/HindiKhabar/index.m3u8?e=1784102554&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=815bee841efa174fe7bce8b61da9833e
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## India Today
- EXTINF: #EXTINF:-1 tvg-id="bd05c25c-2a31-496c-9534-1ab9c8e62a33" tvg-name="India Today" tvg-logo="https://s3.aynaott.com/storage/49b496bca6d7c67d53431e9238f83397" group-title="News",India Today
- tvg-name: India Today
- tvg-id: bd05c25c-2a31-496c-9534-1ab9c8e62a33
- Logo: https://s3.aynaott.com/storage/49b496bca6d7c67d53431e9238f83397
- Group: News
- Stream: https://feeds.intoday.in/hltapps/api/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.436s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News 1 India
- EXTINF: #EXTINF:-1 tvg-id="a7a2ca97-da11-42fb-8310-db584907c81e" tvg-name="News 1 India" tvg-logo="https://s3.aynaott.com/storage/c643b3f7d7f79ad3913b5d2037f13a88" group-title="News",News 1 India
- tvg-name: News 1 India
- tvg-id: a7a2ca97-da11-42fb-8310-db584907c81e
- Logo: https://s3.aynaott.com/storage/c643b3f7d7f79ad3913b5d2037f13a88
- Group: News
- Stream: https://tvsen6.aynaott.com/TaVfw58T/index.m3u8?e=1784102555&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=48799eef4dce6bc5c63337d0e5a2312c
- Tier: WEAK (2/3 passed)
- Average latency: 0.549s
- Probe results: http_404, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sadhna Prime News
- EXTINF: #EXTINF:-1 tvg-id="b358a9bf-6c73-4901-bde6-0250b67330bc" tvg-name="Sadhna Prime News" tvg-logo="https://s3.aynaott.com/storage/80e4113d034ad20bcbea341dcb4ae27e" group-title="News",Sadhna Prime News
- tvg-name: Sadhna Prime News
- tvg-id: b358a9bf-6c73-4901-bde6-0250b67330bc
- Logo: https://s3.aynaott.com/storage/80e4113d034ad20bcbea341dcb4ae27e
- Group: News
- Stream: https://tvsen6.aynaott.com/WZUs6gAU/index.m3u8?e=1784102556&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=49ac20f3ecb8e9577b16afd7195615fa
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## News Nation
- EXTINF: #EXTINF:-1 tvg-id="4d545a29-276d-4843-97d7-533f94056c91" tvg-name="News Nation" tvg-logo="https://s3.aynaott.com/storage/1001f1d96d63da3ced733a843613b6e0" group-title="News",News Nation
- tvg-name: News Nation
- tvg-id: 4d545a29-276d-4843-97d7-533f94056c91
- Logo: https://s3.aynaott.com/storage/1001f1d96d63da3ced733a843613b6e0
- Group: News
- Stream: https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/6cd2f649739a45ca9de1daf81cc7d0f2/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.186s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ATN News
- EXTINF: #EXTINF:-1 tvg-id="a0a29f90-f7c2-4cc2-b0b4-667253585b84" tvg-name="ATN News" tvg-logo="https://s3.aynaott.com/storage/8a3c5215dc0b943dc0a80333c0ab21ce" group-title="News",ATN News
- tvg-name: ATN News
- tvg-id: a0a29f90-f7c2-4cc2-b0b4-667253585b84
- Logo: https://s3.aynaott.com/storage/8a3c5215dc0b943dc0a80333c0ab21ce
- Group: News
- Stream: https://tvsen6.aynaott.com/da6WMXAk/index.m3u8?e=1784102557&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=11c7f2ed16c910de7308032faaf7a7ec
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## ANB News
- EXTINF: #EXTINF:-1 tvg-id="2b78b6b0-5711-438d-b2ec-33313b1806f4" tvg-name="ANB News" tvg-logo="https://s3.aynaott.com/storage/4ec06dcab54cbbf5b204f797555e6b31" group-title="News",ANB News
- tvg-name: ANB News
- tvg-id: 2b78b6b0-5711-438d-b2ec-33313b1806f4
- Logo: https://s3.aynaott.com/storage/4ec06dcab54cbbf5b204f797555e6b31
- Group: News
- Stream: https://tvsen6.aynaott.com/H5aeGVSj/index.m3u8?e=1784102558&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=d854e648379933601524b35077263247
- Tier: WEAK (2/3 passed)
- Average latency: 0.542s
- Probe results: hls_manifest_child_and_segment_pass, http_404, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Channel I
- EXTINF: #EXTINF:-1 tvg-id="20714fd4-dc3c-46d6-924f-3038d61f027c" tvg-name="Channel I" tvg-logo="https://s3.aynaott.com/storage/8e998f20a9cc52cb8eb1f52a5bf38204" group-title="Bangla",Channel I
- tvg-name: Channel I
- tvg-id: 20714fd4-dc3c-46d6-924f-3038d61f027c
- Logo: https://s3.aynaott.com/storage/8e998f20a9cc52cb8eb1f52a5bf38204
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/FNHpYvGZ7FkCE10PwTHm/index.m3u8?e=1784102558&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=1b6ef0107d8addd36bcab3ca1175877a
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / curated_exact_channel_identity
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## NTV
- EXTINF: #EXTINF:-1 tvg-id="1a2c8ec3-61d5-4355-80e2-fc3c9b178a0d" tvg-name="NTV" tvg-logo="https://s3.aynaott.com/storage/1a619c9b917eb35898020cd323e415a7" group-title="Bangla",NTV
- tvg-name: NTV
- tvg-id: 1a2c8ec3-61d5-4355-80e2-fc3c9b178a0d
- Logo: https://s3.aynaott.com/storage/1a619c9b917eb35898020cd323e415a7
- Group: Bangla
- Stream: https://tvsen5.aynaott.com/JHPxHAWonztVucyc4GzF/index.m3u8?e=1784102559&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=d26add1c49d848c9199b708427134979
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / curated_exact_channel_identity
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Bangla Vision
- EXTINF: #EXTINF:-1 tvg-id="21e75798-3b6a-4214-9d93-b3fecaa4e700" tvg-name="Bangla Vision" tvg-logo="https://s3.aynaott.com/storage/788ab3e49b2aa6af247722762ed6e72a" group-title="Bangla",Bangla Vision
- tvg-name: Bangla Vision
- tvg-id: 21e75798-3b6a-4214-9d93-b3fecaa4e700
- Logo: https://s3.aynaott.com/storage/788ab3e49b2aa6af247722762ed6e72a
- Group: Bangla
- Stream: https://tvsen5.aynaott.com/banglavision/index.m3u8?e=1784102560&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=ddcd867c4b5ff4b8041ee4e513423464
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## RTV
- EXTINF: #EXTINF:-1 tvg-id="70e97db9-5a9e-4642-874e-af3d30ba9925" tvg-name="RTV" tvg-logo="https://s3.aynaott.com/storage/094587a26f2c5e4f2962104728ec8c5d" group-title="Bangla",RTV
- tvg-name: RTV
- tvg-id: 70e97db9-5a9e-4642-874e-af3d30ba9925
- Logo: https://s3.aynaott.com/storage/094587a26f2c5e4f2962104728ec8c5d
- Group: Bangla
- Stream: https://tvsen5.aynaott.com/RtvHD/index.m3u8?e=1784102560&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=341d28b0504fc6b2cb3fd78fafa0a854
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / curated_exact_channel_identity
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## ATN Bangla
- EXTINF: #EXTINF:-1 tvg-id="9046949b-9847-4b5d-96c1-e82b0734444b" tvg-name="ATN Bangla" tvg-logo="https://s3.aynaott.com/storage/eff41809fca04f7c1da5481e135d7913" group-title="Bangla",ATN Bangla
- tvg-name: ATN Bangla
- tvg-id: 9046949b-9847-4b5d-96c1-e82b0734444b
- Logo: https://s3.aynaott.com/storage/eff41809fca04f7c1da5481e135d7913
- Group: Bangla
- Stream: https://tvsen5.aynaott.com/atnbangla/index.m3u8?e=1784102561&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=a4c195d9bcdfa5daa8df1dfd6b28455b
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / curated_exact_channel_identity
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## ETV
- EXTINF: #EXTINF:-1 tvg-id="b3f0df76-15ba-4ede-a7de-bbaaf23a630e" tvg-name="ETV" tvg-logo="https://s3.aynaott.com/storage/8a1af81802b0728c064c2adabcdc72c8" group-title="Bangla",ETV
- tvg-name: ETV
- tvg-id: b3f0df76-15ba-4ede-a7de-bbaaf23a630e
- Logo: https://s3.aynaott.com/storage/8a1af81802b0728c064c2adabcdc72c8
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/y4mEVZNAbeNWTbd6Z2Pw/index.m3u8?e=1784102562&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=7e70b215021d5b63d625a677bec65a1d
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Maasranga TV
- EXTINF: #EXTINF:-1 tvg-id="9a94b22f-c4a4-4150-8eb9-129d0ddeb934" tvg-name="Maasranga TV" tvg-logo="https://s3.aynaott.com/storage/1b5cb8c7901739cd7d201a38d2ab4737" group-title="Bangla",Maasranga TV
- tvg-name: Maasranga TV
- tvg-id: 9a94b22f-c4a4-4150-8eb9-129d0ddeb934
- Logo: https://s3.aynaott.com/storage/1b5cb8c7901739cd7d201a38d2ab4737
- Group: Bangla
- Stream: https://tvsen5.aynaott.com/maasrangatv/index.m3u8?e=1784102562&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=2044540ee613d44b1175f2885b2ab1ee
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / curated_exact_channel_identity
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Deepto TV
- EXTINF: #EXTINF:-1 tvg-id="0be12af9-e713-4c65-b4ed-b735793a0418" tvg-name="Deepto TV" tvg-logo="https://s3.aynaott.com/storage/76717b7a598a30815a1bdb16ecd3af6c" group-title="Bangla",Deepto TV
- tvg-name: Deepto TV
- tvg-id: 0be12af9-e713-4c65-b4ed-b735793a0418
- Logo: https://s3.aynaott.com/storage/76717b7a598a30815a1bdb16ecd3af6c
- Group: Bangla
- Stream: https://tvsen5.aynaott.com/tK2BNdfsdfsdf/index.m3u8?e=1784102563&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=89a6bfdee0a7ecb358080b2c44f18b41
- Tier: STRONG (3/3 passed)
- Average latency: 0.832s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Ekhon TV
- EXTINF: #EXTINF:-1 tvg-id="0579659b-2854-40d1-ad6a-69b70641ad17" tvg-name="Ekhon TV" tvg-logo="https://s3.aynaott.com/storage/274c30c492e8795c8011d0129113f4bc" group-title="Bangla",Ekhon TV
- tvg-name: Ekhon TV
- tvg-id: 0579659b-2854-40d1-ad6a-69b70641ad17
- Logo: https://s3.aynaott.com/storage/274c30c492e8795c8011d0129113f4bc
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/fbgZV3X17hwWcyfZ4pdb/index.m3u8?e=1784102563&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=b5e80a73380863be907284374bdb2bda
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## SA TV
- EXTINF: #EXTINF:-1 tvg-id="d07563b0-7580-4cbd-a7c9-e67535c0164a" tvg-name="SA TV" tvg-logo="https://s3.aynaott.com/storage/f710d2ff532cb7e7b75566232c5b72d3" group-title="Bangla",SA TV
- tvg-name: SA TV
- tvg-id: d07563b0-7580-4cbd-a7c9-e67535c0164a
- Logo: https://s3.aynaott.com/storage/f710d2ff532cb7e7b75566232c5b72d3
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/rELXiuUXqbgzPb06Npom/index.m3u8?e=1784102564&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=ed25297bf867135d78cb6ad3e1c2b495
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Asian TV
- EXTINF: #EXTINF:-1 tvg-id="4d629b90-cfc2-4426-9eef-62b879efdb02" tvg-name="Asian TV" tvg-logo="https://s3.aynaott.com/storage/5282cec3a2e9349b750540d658cf1b6c" group-title="Bangla",Asian TV
- tvg-name: Asian TV
- tvg-id: 4d629b90-cfc2-4426-9eef-62b879efdb02
- Logo: https://s3.aynaott.com/storage/5282cec3a2e9349b750540d658cf1b6c
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/pKb5k6NnzxsKpWUs6E8M/index.m3u8?e=1784102565&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=e4293f68c5bc8aa8e6ac3e088ca754f4
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Gazi TV
- EXTINF: #EXTINF:-1 tvg-id="b1808fb2-8892-49dc-965e-d038e5334995" tvg-name="Gazi TV" tvg-logo="https://s3.aynaott.com/storage/417a833f6d83021c99bfc3d4176610f4" group-title="Bangla",Gazi TV
- tvg-name: Gazi TV
- tvg-id: b1808fb2-8892-49dc-965e-d038e5334995
- Logo: https://s3.aynaott.com/storage/417a833f6d83021c99bfc3d4176610f4
- Group: Bangla
- Stream: https://tvsen5.aynaott.com/Ravc7gPCZpxk/index.m3u8?e=1784102565&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=36497099fc726a799b13d41016259efc
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Channel 9
- EXTINF: #EXTINF:-1 tvg-id="56f7abf3-1586-4f6d-9df2-1726ccb43779" tvg-name="Channel 9" tvg-logo="https://s3.aynaott.com/storage/a959f06b4fc9e1421f867b6c1601fe43" group-title="Bangla",Channel 9
- tvg-name: Channel 9
- tvg-id: 56f7abf3-1586-4f6d-9df2-1726ccb43779
- Logo: https://s3.aynaott.com/storage/a959f06b4fc9e1421f867b6c1601fe43
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/kajlsd57jnkdf/index.m3u8?e=1784102566&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=de9d33cfd8daf9a7f2e56a88534d0548
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## IBTV USA
- EXTINF: #EXTINF:-1 tvg-id="f7f53551-5bcf-4704-9652-18a8b70568ca" tvg-name="IBTV USA" tvg-logo="https://s3.aynaott.com/storage/1678abdbf203bb77af4bbf2905a3de59" group-title="Bangla",IBTV USA
- tvg-name: IBTV USA
- tvg-id: f7f53551-5bcf-4704-9652-18a8b70568ca
- Logo: https://s3.aynaott.com/storage/1678abdbf203bb77af4bbf2905a3de59
- Group: Bangla
- Stream: https://tvsen7.aynaott.com/ibtvusa/index.m3u8?e=1784102566&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=3bc7a2a5fe20a69e8fadc40261b2cbba
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Duronto TV
- EXTINF: #EXTINF:-1 tvg-id="9ab9aa29-3d3b-4527-ab47-d9b69f0ea80c" tvg-name="Duronto TV" tvg-logo="https://s3.aynaott.com/storage/51f1530c076c027e431bf18a49613f0b" group-title="Bangla",Duronto TV
- tvg-name: Duronto TV
- tvg-id: 9ab9aa29-3d3b-4527-ab47-d9b69f0ea80c
- Logo: https://s3.aynaott.com/storage/51f1530c076c027e431bf18a49613f0b
- Group: Bangla
- Stream: https://tvsen5.aynaott.com/6xyZ3N4oHv2KBJdB6W4p/index.fmp4.m3u8?token=26849003e1fe1bed0b0c40f6d3be853eb9a2b4f7-6a6a5971089a426fc1829aad7d929e8a-1784095967-1784095067&remote=no_check_ip
- Tier: STRONG (3/3 passed)
- Average latency: 0.849s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## MADANI TV
- EXTINF: #EXTINF:-1 tvg-id="32acaaeb-2b3b-4979-98d9-b45deecde3ec" tvg-name="MADANI TV" tvg-logo="https://s3.aynaott.com/storage/813fca9bc7df9a4810efe2eb87c57039" group-title="Bangla",MADANI TV
- tvg-name: MADANI TV
- tvg-id: 32acaaeb-2b3b-4979-98d9-b45deecde3ec
- Logo: https://s3.aynaott.com/storage/813fca9bc7df9a4810efe2eb87c57039
- Group: Bangla
- Stream: https://tvsen7.aynaott.com/MadaniTV/index.m3u8?e=1784102568&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=53ed67e964fe885411421a49f01856fb
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Peace TV Bangla HD
- EXTINF: #EXTINF:-1 tvg-id="d0828e90-a8b9-4d2b-9bf7-ab996578147a" tvg-name="Peace TV Bangla HD" tvg-logo="https://s3.aynaott.com/storage/e33b23f7dc3d39008d672952c33069d4" group-title="Bangla",Peace TV Bangla HD
- tvg-name: Peace TV Bangla HD
- tvg-id: d0828e90-a8b9-4d2b-9bf7-ab996578147a
- Logo: https://s3.aynaott.com/storage/e33b23f7dc3d39008d672952c33069d4
- Group: Bangla
- Stream: https://tvsen7.aynaott.com/xM9hpJpqLqs83ZrvkeBG/index.m3u8?e=1784102568&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=90ea05f54cbc7e469d26591ca7a526e4
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Bangla TV
- EXTINF: #EXTINF:-1 tvg-id="addb7014-1d2e-41d8-982d-7cafbdc48770" tvg-name="Bangla TV" tvg-logo="https://s3.aynaott.com/storage/e42ecfa90e3d6b15bdb7fea5ef673864" group-title="Bangla",Bangla TV
- tvg-name: Bangla TV
- tvg-id: addb7014-1d2e-41d8-982d-7cafbdc48770
- Logo: https://s3.aynaott.com/storage/e42ecfa90e3d6b15bdb7fea5ef673864
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/39ee93nUbCCmm5LsyD4t/index.m3u8?e=1784102569&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=fb1f6e0c49c7406611ea2bbd605ed275
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Desh TV
- EXTINF: #EXTINF:-1 tvg-id="dd8c50e9-5dad-4cb9-9df8-5763e95281ad" tvg-name="Desh TV" tvg-logo="https://s3.aynaott.com/storage/d10390e5434e8cb44172257abd714beb" group-title="Bangla",Desh TV
- tvg-name: Desh TV
- tvg-id: dd8c50e9-5dad-4cb9-9df8-5763e95281ad
- Logo: https://s3.aynaott.com/storage/d10390e5434e8cb44172257abd714beb
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/ryFkXfd1a4CQ7mMdc820/index.m3u8?e=1784102570&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=78b23c868a34420397be9c985d04db9b
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Boishakhi TV
- EXTINF: #EXTINF:-1 tvg-id="92890d5c-473a-454c-ad10-2c6c0c91062a" tvg-name="Boishakhi TV" tvg-logo="https://s3.aynaott.com/storage/58658d4594ca1ff3c5031c9d8e3d9fc0" group-title="Bangla",Boishakhi TV
- tvg-name: Boishakhi TV
- tvg-id: 92890d5c-473a-454c-ad10-2c6c0c91062a
- Logo: https://s3.aynaott.com/storage/58658d4594ca1ff3c5031c9d8e3d9fc0
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/1d3uG9VCgrR9DRtWZM57/index.m3u8?e=1784102570&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=04a0e9e55654c1f01a51941732d5fe10
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Mohona TV
- EXTINF: #EXTINF:-1 tvg-id="6662e038-604e-4cdc-87f7-8ec1cdf77a5e" tvg-name="Mohona TV" tvg-logo="https://s3.aynaott.com/storage/73082846fdc15d9f0e7268b104c55d92" group-title="Bangla",Mohona TV
- tvg-name: Mohona TV
- tvg-id: 6662e038-604e-4cdc-87f7-8ec1cdf77a5e
- Logo: https://s3.aynaott.com/storage/73082846fdc15d9f0e7268b104c55d92
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/AkyX5dunzju4cpo26dr7/index.m3u8?e=1784102571&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=8b1f5c5cb085762a45bd961bb900f98a
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## NEXUS TV
- EXTINF: #EXTINF:-1 tvg-id="e64e1c11-1167-43a1-9e0f-995cbf6f7ff9" tvg-name="NEXUS TV" tvg-logo="https://s3.aynaott.com/storage/90635c3edf6e3c8dd92210b7248f1fa0" group-title="Bangla",NEXUS TV
- tvg-name: NEXUS TV
- tvg-id: e64e1c11-1167-43a1-9e0f-995cbf6f7ff9
- Logo: https://s3.aynaott.com/storage/90635c3edf6e3c8dd92210b7248f1fa0
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/Epm7WrFa/index.m3u8?e=1784102571&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=61db2452abffc778eb75333c98c136a2
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Bijoy TV
- EXTINF: #EXTINF:-1 tvg-id="f7c89459-37bf-4129-904d-33b0a4c0d590" tvg-name="Bijoy TV" tvg-logo="https://s3.aynaott.com/storage/f23d6f82c1a16458fe0e4c6f11b8fd87" group-title="Bangla",Bijoy TV
- tvg-name: Bijoy TV
- tvg-id: f7c89459-37bf-4129-904d-33b0a4c0d590
- Logo: https://s3.aynaott.com/storage/f23d6f82c1a16458fe0e4c6f11b8fd87
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/N8Xbo5vdwVU6sF43RsW0/index.m3u8?e=1784102572&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=e11a2b199c36c7359982e55ec018196d
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Global TV
- EXTINF: #EXTINF:-1 tvg-id="0ac6af3d-acce-4d9d-9ce5-32d4b53f9326" tvg-name="Global TV" tvg-logo="https://s3.aynaott.com/storage/ffd7ba9b76ad555933f94bcb7ff26b44" group-title="Bangla",Global TV
- tvg-name: Global TV
- tvg-id: 0ac6af3d-acce-4d9d-9ce5-32d4b53f9326
- Logo: https://s3.aynaott.com/storage/ffd7ba9b76ad555933f94bcb7ff26b44
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/y0q9eFAuquAtvTxRzUHq/index.m3u8?e=1784102573&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=3b36e6e9d0ee3e8ec8ddd9a8c61acf71
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## My TV
- EXTINF: #EXTINF:-1 tvg-id="c0480a4a-f066-4a20-9f7d-73bbd852260f" tvg-name="My TV" tvg-logo="https://s3.aynaott.com/storage/c5b2c623863fbe4033d59d52ff7371ac" group-title="Bangla",My TV
- tvg-name: My TV
- tvg-id: c0480a4a-f066-4a20-9f7d-73bbd852260f
- Logo: https://s3.aynaott.com/storage/c5b2c623863fbe4033d59d52ff7371ac
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/XMpHaEf0ANBhv8w6NWR7/index.m3u8?e=1784102573&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=ae3f9c12e1d065b5ae78d27fb2e192fc
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Ananda TV
- EXTINF: #EXTINF:-1 tvg-id="a108c4e9-ccfa-42f2-8f8f-169ded28cca2" tvg-name="Ananda TV" tvg-logo="https://s3.aynaott.com/storage/897698f593fc07974fc46881a440733d" group-title="Bangla",Ananda TV
- tvg-name: Ananda TV
- tvg-id: a108c4e9-ccfa-42f2-8f8f-169ded28cca2
- Logo: https://s3.aynaott.com/storage/897698f593fc07974fc46881a440733d
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/LeUAm4F1iixYns3s3Non/index.m3u8?e=1784102574&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=ca7c19dec6024bf61b0aa2c509cf45df
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## BTV NATIONAL HD
- EXTINF: #EXTINF:-1 tvg-id="a0e6e9b6-b20b-4f54-82d6-881bef762cfd" tvg-name="BTV NATIONAL HD" tvg-logo="https://s3.aynaott.com/storage/9b6f35f73a099b7a5885a970523c5f78" group-title="Bangla",BTV NATIONAL HD
- tvg-name: BTV NATIONAL HD
- tvg-id: a0e6e9b6-b20b-4f54-82d6-881bef762cfd
- Logo: https://s3.aynaott.com/storage/9b6f35f73a099b7a5885a970523c5f78
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/AQLYTPfXtjm5x7zj7AsM/index.m3u8?e=1784102574&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=c77a7f71fb9c8690eec45bed699ba960
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## BTV World
- EXTINF: #EXTINF:-1 tvg-id="888a4c91-241e-47de-b9e5-11495d6cc596" tvg-name="BTV World" tvg-logo="https://s3.aynaott.com/storage/b30147b97d86754e4b97fc2989628391" group-title="Bangla",BTV World
- tvg-name: BTV World
- tvg-id: 888a4c91-241e-47de-b9e5-11495d6cc596
- Logo: https://s3.aynaott.com/storage/b30147b97d86754e4b97fc2989628391
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/opREbXLqJ2HFYPCXTJBa/index.m3u8?e=1784102575&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=c85b53f4cee30af4a19d4b9ad0cd60c7
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / curated_exact_channel_identity
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## BTV CTG
- EXTINF: #EXTINF:-1 tvg-id="7c5fee98-96e2-43df-95f4-ae8ded8e9efe" tvg-name="BTV CTG" tvg-logo="https://s3.aynaott.com/storage/00da8a07fb26b2fb79359ee535e4c7bc" group-title="Bangla",BTV CTG
- tvg-name: BTV CTG
- tvg-id: 7c5fee98-96e2-43df-95f4-ae8ded8e9efe
- Logo: https://s3.aynaott.com/storage/00da8a07fb26b2fb79359ee535e4c7bc
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/TjGR1GcxKetHNVcMVxbq/index.m3u8?e=1784102576&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=901c0ca2f1ba54041a543dce43641c12
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Drama 24
- EXTINF: #EXTINF:-1 tvg-id="c7b00628-bc52-4609-be0a-ad02a16e4c04" tvg-name="Drama 24" tvg-logo="https://s3.aynaott.com/storage/08773290bf83a917aebc07810f12ed49" group-title="Bangla",Drama 24
- tvg-name: Drama 24
- tvg-id: c7b00628-bc52-4609-be0a-ad02a16e4c04
- Logo: https://s3.aynaott.com/storage/08773290bf83a917aebc07810f12ed49
- Group: Bangla
- Stream: https://vods2.aynaott.com/gseriesDrama/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.549s
- Probe results: http_404, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Channel S
- EXTINF: #EXTINF:-1 tvg-id="4ad49dd5-0c57-4f51-b397-ffae807f008b" tvg-name="Channel S" tvg-logo="https://s3.aynaott.com/storage/342b1a51814ed9946fe36ac4999d82a2" group-title="Bangla",Channel S
- tvg-name: Channel S
- tvg-id: 4ad49dd5-0c57-4f51-b397-ffae807f008b
- Logo: https://s3.aynaott.com/storage/342b1a51814ed9946fe36ac4999d82a2
- Group: Bangla
- Stream: https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI/chsukoff.stream/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.226s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Green TV HD
- EXTINF: #EXTINF:-1 tvg-id="ae87cbb4-8054-41e5-99ee-df09d9e0ac5e" tvg-name="Green TV HD" tvg-logo="https://s3.aynaott.com/storage/499219599639007120dc540bdc6e7d9d" group-title="Bangla",Green TV HD
- tvg-name: Green TV HD
- tvg-id: ae87cbb4-8054-41e5-99ee-df09d9e0ac5e
- Logo: https://s3.aynaott.com/storage/499219599639007120dc540bdc6e7d9d
- Group: Bangla
- Stream: https://tvsen6.aynaott.com/cLuA3hJR/index.m3u8?e=1784102578&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=57bcdefd396bd85d72461ff29cbde00d
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Thikana
- EXTINF: #EXTINF:-1 tvg-id="dba3bf51-175c-4815-9754-5e727e5d6250" tvg-name="Thikana" tvg-logo="https://s3.aynaott.com/storage/6d1aaa03b84a69992940873fc11af8fc" group-title="Bangla",Thikana
- tvg-name: Thikana
- tvg-id: dba3bf51-175c-4815-9754-5e727e5d6250
- Logo: https://s3.aynaott.com/storage/6d1aaa03b84a69992940873fc11af8fc
- Group: Bangla
- Stream: https://5dd3981940faa.streamlock.net:443/thikanatv/thikanatv/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.259s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Cartoon Network
- EXTINF: #EXTINF:-1 tvg-id="e73ffada-f80a-4c23-9bd8-76142e41c389" tvg-name="Cartoon Network" tvg-logo="https://s3.aynaott.com/storage/a89142109d049ae325fd1681b50bfffb" group-title="Kids",Cartoon Network
- tvg-name: Cartoon Network
- tvg-id: e73ffada-f80a-4c23-9bd8-76142e41c389
- Logo: https://s3.aynaott.com/storage/a89142109d049ae325fd1681b50bfffb
- Group: Kids
- Stream: https://tvsen5.aynaott.com/cartoonnetwork/index.m3u8?e=1784102579&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=9563d33da06516fd262e9156a110a8d8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Disney JR
- EXTINF: #EXTINF:-1 tvg-id="a9791899-66f2-4b94-9521-c333498f7ab9" tvg-name="Disney JR" tvg-logo="https://s3.aynaott.com/storage/31a070024b6516e3738baec70168f0b6" group-title="Kids",Disney JR
- tvg-name: Disney JR
- tvg-id: a9791899-66f2-4b94-9521-c333498f7ab9
- Logo: https://s3.aynaott.com/storage/31a070024b6516e3738baec70168f0b6
- Group: Kids
- Stream: https://tvsen7.aynaott.com/disneyjr/index.m3u8?e=1784102580&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=6a87c2e077df270ccd0de2c2e611177c
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Nicktoons
- EXTINF: #EXTINF:-1 tvg-id="3830c379-539b-4e18-9943-9664574c850b" tvg-name="Nicktoons" tvg-logo="https://s3.aynaott.com/storage/a130687320f6b07db4bc3729b9d5e96e" group-title="Kids",Nicktoons
- tvg-name: Nicktoons
- tvg-id: 3830c379-539b-4e18-9943-9664574c850b
- Logo: https://s3.aynaott.com/storage/a130687320f6b07db4bc3729b9d5e96e
- Group: Kids
- Stream: https://tvsen5.aynaott.com/nicktoons/index.m3u8?e=1784102580&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=8eaa14af29c832e9b2b22399a5dfd762
- Tier: STRONG (3/3 passed)
- Average latency: 0.812s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Nickjr
- EXTINF: #EXTINF:-1 tvg-id="c197b1bc-8909-4176-a50f-f855a4a51c1f" tvg-name="Nickjr" tvg-logo="https://s3.aynaott.com/storage/921409bfe77e2e3d32492116bc22fa3e" group-title="Kids",Nickjr
- tvg-name: Nickjr
- tvg-id: c197b1bc-8909-4176-a50f-f855a4a51c1f
- Logo: https://s3.aynaott.com/storage/921409bfe77e2e3d32492116bc22fa3e
- Group: Kids
- Stream: https://tvsen5.aynaott.com/nickjr/index.m3u8?e=1784102581&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=1a9cf0bc5e79f08de29d345545216d31
- Tier: STRONG (3/3 passed)
- Average latency: 0.83s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Discovery Family
- EXTINF: #EXTINF:-1 tvg-id="6aa7469a-89a8-4c46-a141-90fe1fff7893" tvg-name="Discovery Family" tvg-logo="https://s3.aynaott.com/storage/3f7983c0bc7cacd206dd195a2eff6b10" group-title="Kids",Discovery Family
- tvg-name: Discovery Family
- tvg-id: 6aa7469a-89a8-4c46-a141-90fe1fff7893
- Logo: https://s3.aynaott.com/storage/3f7983c0bc7cacd206dd195a2eff6b10
- Group: Kids
- Stream: https://tvsen5.aynaott.com/discoveryfamily/index.m3u8?e=1784102581&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=7551ec4daacd3d773ab2a992615f1f6c
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Disney Channel
- EXTINF: #EXTINF:-1 tvg-id="1d7ad29d-ee4d-4590-a446-7db6d6aea230" tvg-name="Disney Channel" tvg-logo="https://s3.aynaott.com/storage/a0c74b576321da5aa33a69806401caf1" group-title="Kids",Disney Channel
- tvg-name: Disney Channel
- tvg-id: 1d7ad29d-ee4d-4590-a446-7db6d6aea230
- Logo: https://s3.aynaott.com/storage/a0c74b576321da5aa33a69806401caf1
- Group: Kids
- Stream: https://tvsen7.aynaott.com/disney/index.m3u8?e=1784102582&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=a212272f110a3334f0ef1dab82346a2c
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Disney XD
- EXTINF: #EXTINF:-1 tvg-id="1f6fd722-dea2-4463-8938-81e6bdc94189" tvg-name="Disney XD" tvg-logo="https://s3.aynaott.com/storage/f9b945284524683f1de8beb07ded8989" group-title="Kids",Disney XD
- tvg-name: Disney XD
- tvg-id: 1f6fd722-dea2-4463-8938-81e6bdc94189
- Logo: https://s3.aynaott.com/storage/f9b945284524683f1de8beb07ded8989
- Group: Kids
- Stream: https://tvsen5.aynaott.com/disneyxd/index.m3u8?e=1784102583&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=ef40738201244a8d2cd440ce648b5fc6
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Family JR
- EXTINF: #EXTINF:-1 tvg-id="d188a20a-8640-4511-a228-3a141c675629" tvg-name="Family JR" tvg-logo="https://s3.aynaott.com/storage/ca9edd253c97a2c67fcd856f43a31702" group-title="Kids",Family JR
- tvg-name: Family JR
- tvg-id: d188a20a-8640-4511-a228-3a141c675629
- Logo: https://s3.aynaott.com/storage/ca9edd253c97a2c67fcd856f43a31702
- Group: Kids
- Stream: https://tvsen5.aynaott.com/familyjr/index.m3u8?e=1784102583&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=f07cdf73f07a49d18a334d98b734ddf4
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Nickelodeon
- EXTINF: #EXTINF:-1 tvg-id="d8c19a31-9752-40cd-a392-fb95928a66b8" tvg-name="Nickelodeon" tvg-logo="https://s3.aynaott.com/storage/bb2375af2d1ff8666f2c24fbcec3c541" group-title="Kids",Nickelodeon
- tvg-name: Nickelodeon
- tvg-id: d8c19a31-9752-40cd-a392-fb95928a66b8
- Logo: https://s3.aynaott.com/storage/bb2375af2d1ff8666f2c24fbcec3c541
- Group: Kids
- Stream: https://tvsen7.aynaott.com/nicklodean/index.m3u8?e=1784102584&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=81eb7a6fadc0212e5a961b40ee037c49
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Teen Nick
- EXTINF: #EXTINF:-1 tvg-id="319225e9-8bd9-4848-a93b-fd5737809b0c" tvg-name="Teen Nick" tvg-logo="https://s3.aynaott.com/storage/5739277278d596533abbacc60ea694be" group-title="Kids",Teen Nick
- tvg-name: Teen Nick
- tvg-id: 319225e9-8bd9-4848-a93b-fd5737809b0c
- Logo: https://s3.aynaott.com/storage/5739277278d596533abbacc60ea694be
- Group: Kids
- Stream: https://tvsen7.aynaott.com/teennick/index.m3u8?e=1784102584&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=d43b3bb62ef7f77b2a1199b0cbd11f74
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## TVCARiB Kids & Teens
- EXTINF: #EXTINF:-1 tvg-id="1486a1c3-9efe-48f7-8c7a-fe61a939d60a" tvg-name="TVCARiB Kids & Teens" tvg-logo="https://s3.aynaott.com/storage/c6fde511a99e5134dbf12b77da386cb6" group-title="Kids",TVCARiB Kids & Teens
- tvg-name: TVCARiB Kids & Teens
- tvg-id: 1486a1c3-9efe-48f7-8c7a-fe61a939d60a
- Logo: https://s3.aynaott.com/storage/c6fde511a99e5134dbf12b77da386cb6
- Group: Kids
- Stream: https://cdn.mycloudstream.io/hls/live/broadcast/nro19k2h/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.179s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Kids Pang TV
- EXTINF: #EXTINF:-1 tvg-id="79242874-bae7-449f-aec0-2bfe9593c694" tvg-name="Kids Pang TV" tvg-logo="https://s3.aynaott.com/storage/bc2a021f901e4d1de4948f314536c1bf" group-title="Kids",Kids Pang TV
- tvg-name: Kids Pang TV
- tvg-id: 79242874-bae7-449f-aec0-2bfe9593c694
- Logo: https://s3.aynaott.com/storage/bc2a021f901e4d1de4948f314536c1bf
- Group: Kids
- Stream: https://newidco-kidspangtv-1-us.roku.wurl.tv/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Dios Te Ve Kids
- EXTINF: #EXTINF:-1 tvg-id="a8b5e07e-b775-415f-b71f-9391bacc9e30" tvg-name="Dios Te Ve Kids" tvg-logo="https://s3.aynaott.com/storage/6712a3c8a28689cfda4148faf095fa67" group-title="Kids",Dios Te Ve Kids
- tvg-name: Dios Te Ve Kids
- tvg-id: a8b5e07e-b775-415f-b71f-9391bacc9e30
- Logo: https://s3.aynaott.com/storage/6712a3c8a28689cfda4148faf095fa67
- Group: Kids
- Stream: https://s.emisoras.tv:8081/diostevekids/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.088s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Moonbug Kids
- EXTINF: #EXTINF:-1 tvg-id="240c79af-7625-4384-9052-88dd73134ea1" tvg-name="Moonbug Kids" tvg-logo="https://s3.aynaott.com/storage/d9b8deaf735ee0954260c7b3b61f508d" group-title="Kids",Moonbug Kids
- tvg-name: Moonbug Kids
- tvg-id: 240c79af-7625-4384-9052-88dd73134ea1
- Logo: https://s3.aynaott.com/storage/d9b8deaf735ee0954260c7b3b61f508d
- Group: Kids
- Stream: https://tvsen6.aynaott.com/MoonbugKids/index.m3u8?e=1784102587&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=bb483e4de44847e04d2d1fbbf8098cd7
- Tier: STRONG (3/3 passed)
- Average latency: 0.819s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## 3ABN Kids
- EXTINF: #EXTINF:-1 tvg-id="8a87e892-cbf1-4361-8d46-06cce682c902" tvg-name="3ABN Kids" tvg-logo="https://s3.aynaott.com/storage/76e36f75bf11c815a76c5622d627c814" group-title="Kids",3ABN Kids
- tvg-name: 3ABN Kids
- tvg-id: 8a87e892-cbf1-4361-8d46-06cce682c902
- Logo: https://s3.aynaott.com/storage/76e36f75bf11c815a76c5622d627c814
- Group: Kids
- Stream: https://tvsen6.aynaott.com/3abnkids/index.m3u8?e=1784102588&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=3a88dd05abf3d2a88da7c3754b99c5e6
- Tier: STRONG (3/3 passed)
- Average latency: 0.811s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## PBS Kids
- EXTINF: #EXTINF:-1 tvg-id="02653ebb-8b8b-4812-92d0-8ecff656fc3f" tvg-name="PBS Kids" tvg-logo="https://s3.aynaott.com/storage/e15930189f48df6d429c269bd1edea99" group-title="Kids",PBS Kids
- tvg-name: PBS Kids
- tvg-id: 02653ebb-8b8b-4812-92d0-8ecff656fc3f
- Logo: https://s3.aynaott.com/storage/e15930189f48df6d429c269bd1edea99
- Group: Kids
- Stream: https://2-fss-2.streamhoster.com/pl_140/amlst:200914-1298290/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.145s
- Probe results: hls_playlist_has_no_child, hls_playlist_has_no_child, hls_playlist_has_no_child
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: USA / MEDIUM / curated_exact_channel_identity
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Sony ATTH
- EXTINF: #EXTINF:-1 tvg-id="79c26f90-3a3e-43eb-9173-1c78bbbd5013" tvg-name="Sony ATTH" tvg-logo="https://s3.aynaott.com/storage/f7bfca4f0a3860067bf2eac37f41214c" group-title="Kids",Sony ATTH
- tvg-name: Sony ATTH
- tvg-id: 79c26f90-3a3e-43eb-9173-1c78bbbd5013
- Logo: https://s3.aynaott.com/storage/f7bfca4f0a3860067bf2eac37f41214c
- Group: Kids
- Stream: https://live20.bozztv.com/giatvplayout7/giatv-209611/index.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: URLError, URLError, URLError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Network 10
- EXTINF: #EXTINF:-1 tvg-id="30c01099-08c9-45d3-91b2-572ca4c173eb" tvg-name="Network 10" tvg-logo="https://s3.aynaott.com/storage/09e356a3181cc613cf5680619d50a5f5" group-title="Hindi",Network 10
- tvg-name: Network 10
- tvg-id: 30c01099-08c9-45d3-91b2-572ca4c173eb
- Logo: https://s3.aynaott.com/storage/09e356a3181cc613cf5680619d50a5f5
- Group: Hindi
- Stream: https://tvsen6.aynaott.com/Network10/index.m3u8?e=1784102589&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=ce8f95de4868ba48e754638e36f90109
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## 9X Tashan
- EXTINF: #EXTINF:-1 tvg-id="dbefbb0b-b2e0-4e34-8108-8852d53ee766" tvg-name="9X Tashan" tvg-logo="https://s3.aynaott.com/storage/5d052254516639955d06182690d3fda2" group-title="Hindi",9X Tashan
- tvg-name: 9X Tashan
- tvg-id: dbefbb0b-b2e0-4e34-8108-8852d53ee766
- Logo: https://s3.aynaott.com/storage/5d052254516639955d06182690d3fda2
- Group: Hindi
- Stream: https://tvsen6.aynaott.com/9X_Tashan/index.m3u8?e=1784102590&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=c021d7a607b33144aa5b0b83089b0fb5
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## 9x Jalwa
- EXTINF: #EXTINF:-1 tvg-id="da617cc0-9209-434c-9156-0f9387182a3f" tvg-name="9x Jalwa" tvg-logo="https://s3.aynaott.com/storage/d2d8f00a60dc64dad6c0181cd86f7869" group-title="Hindi",9x Jalwa
- tvg-name: 9x Jalwa
- tvg-id: da617cc0-9209-434c-9156-0f9387182a3f
- Logo: https://s3.aynaott.com/storage/d2d8f00a60dc64dad6c0181cd86f7869
- Group: Hindi
- Stream: https://tvsen6.aynaott.com/CiPT1VTG8bVekeAZiibd/index.m3u8?e=1784102591&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=6ff3e5a92d4d71f3fc281780d3831c05
- Tier: STRONG (3/3 passed)
- Average latency: 0.815s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Music India
- EXTINF: #EXTINF:-1 tvg-id="6a3da04b-dacc-441f-9549-71da39b5af07" tvg-name="Music India" tvg-logo="https://s3.aynaott.com/storage/20c3a2638df99ece9eb12aabfc03a8c3" group-title="Hindi",Music India
- tvg-name: Music India
- tvg-id: 6a3da04b-dacc-441f-9549-71da39b5af07
- Logo: https://s3.aynaott.com/storage/20c3a2638df99ece9eb12aabfc03a8c3
- Group: Hindi
- Stream: https://cdn-2.pishow.tv/live/226/master.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Goldmines
- EXTINF: #EXTINF:-1 tvg-id="c7f57cda-5a87-48c5-a758-4273db0864d2" tvg-name="Goldmines" tvg-logo="https://s3.aynaott.com/storage/9d0cda929d2a459842a85cce47442776" group-title="Hindi",Goldmines
- tvg-name: Goldmines
- tvg-id: c7f57cda-5a87-48c5-a758-4273db0864d2
- Logo: https://s3.aynaott.com/storage/9d0cda929d2a459842a85cce47442776
- Group: Hindi
- Stream: https://tvsen6.aynaott.com/hKrngve2/index.m3u8?e=1784102592&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=c2995b4981869497cd8659e3a739f2d1
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Goldmines Movies
- EXTINF: #EXTINF:-1 tvg-id="1f8a84b3-8079-4c29-9e73-f219664e9d4d" tvg-name="Goldmines Movies" tvg-logo="https://s3.aynaott.com/storage/f8d9220406fa9ae79006914639f52e9b" group-title="Hindi",Goldmines Movies
- tvg-name: Goldmines Movies
- tvg-id: 1f8a84b3-8079-4c29-9e73-f219664e9d4d
- Logo: https://s3.aynaott.com/storage/f8d9220406fa9ae79006914639f52e9b
- Group: Hindi
- Stream: https://tvsen6.aynaott.com/FsD43fcG/index.m3u8?e=1784102593&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=5da1770fba3540984206a834fafb382a
- Tier: STRONG (3/3 passed)
- Average latency: 0.808s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Goldmines Bollywood
- EXTINF: #EXTINF:-1 tvg-id="b80579f2-22d3-4b12-881e-60139810a791" tvg-name="Goldmines Bollywood" tvg-logo="https://s3.aynaott.com/storage/e92e9e2fb70909f3dd30a8d89e644119" group-title="Hindi",Goldmines Bollywood
- tvg-name: Goldmines Bollywood
- tvg-id: b80579f2-22d3-4b12-881e-60139810a791
- Logo: https://s3.aynaott.com/storage/e92e9e2fb70909f3dd30a8d89e644119
- Group: Hindi
- Stream: https://tvsen6.aynaott.com/55xNrLdf/index.m3u8?e=1784102593&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=bdf9e0d52656d2f220337254a719a208
- Tier: STRONG (3/3 passed)
- Average latency: 0.809s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Dangal 2
- EXTINF: #EXTINF:-1 tvg-id="31e02282-4cac-4747-ac93-bd74be3c78d5" tvg-name="Dangal 2" tvg-logo="https://s3.aynaott.com/storage/67b12df982bbb07b6a5af35d691dbb54" group-title="Hindi",Dangal 2
- tvg-name: Dangal 2
- tvg-id: 31e02282-4cac-4747-ac93-bd74be3c78d5
- Logo: https://s3.aynaott.com/storage/67b12df982bbb07b6a5af35d691dbb54
- Group: Hindi
- Stream: https://tvsen6.aynaott.com/U8SSRsqP/index.m3u8?e=1784102594&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=e51e1a1419a8e13a78b319b915184125
- Tier: STRONG (3/3 passed)
- Average latency: 0.818s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Dangal
- EXTINF: #EXTINF:-1 tvg-id="56217203-21d2-4ca8-af74-b5b037a6f7f0" tvg-name="Dangal" tvg-logo="https://s3.aynaott.com/storage/cb1c3e153b951760fb0396cd27b8a715" group-title="Hindi",Dangal
- tvg-name: Dangal
- tvg-id: 56217203-21d2-4ca8-af74-b5b037a6f7f0
- Logo: https://s3.aynaott.com/storage/cb1c3e153b951760fb0396cd27b8a715
- Group: Hindi
- Stream: https://tvsen6.aynaott.com/uS9QwrbB/index.m3u8?e=1784102594&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=1f2a210560b673b66b0d398f2d6fc2fd
- Tier: STRONG (3/3 passed)
- Average latency: 0.819s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Shemaroo TV
- EXTINF: #EXTINF:-1 tvg-id="2571fc63-ed1e-4107-b92d-bd4335d601dc" tvg-name="Shemaroo TV" tvg-logo="https://s3.aynaott.com/storage/c63628e7301ba1eded68c0f75ab8d903" group-title="Hindi",Shemaroo TV
- tvg-name: Shemaroo TV
- tvg-id: 2571fc63-ed1e-4107-b92d-bd4335d601dc
- Logo: https://s3.aynaott.com/storage/c63628e7301ba1eded68c0f75ab8d903
- Group: Hindi
- Stream: https://tvsen6.aynaott.com/D3NDt6gn/index.m3u8?e=1784102595&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=2347b8a1b6f0ba558b12440528ea38a5
- Tier: STRONG (3/3 passed)
- Average latency: 0.813s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## The Q
- EXTINF: #EXTINF:-1 tvg-id="a787feb3-0d50-41ad-9d43-f2cc02fada70" tvg-name="The Q" tvg-logo="https://s3.aynaott.com/storage/5e07d993dda4763f4c35125fb9734e72" group-title="Hindi",The Q
- tvg-name: The Q
- tvg-id: a787feb3-0d50-41ad-9d43-f2cc02fada70
- Logo: https://s3.aynaott.com/storage/5e07d993dda4763f4c35125fb9734e72
- Group: Hindi
- Stream: https://tvsen6.aynaott.com/3PjZZahm/index.m3u8?e=1784102596&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=92ddc6a5821e135aef133dbd8b8b6fc7
- Tier: STRONG (3/3 passed)
- Average latency: 0.805s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Taaza TV
- EXTINF: #EXTINF:-1 tvg-id="f9f17a87-2cef-4639-9788-f26422ac7fbe" tvg-name="Taaza TV" tvg-logo="https://s3.aynaott.com/storage/01c9cb3e1a4c90da6685700da863f0ce" group-title="Hindi",Taaza TV
- tvg-name: Taaza TV
- tvg-id: f9f17a87-2cef-4639-9788-f26422ac7fbe
- Logo: https://s3.aynaott.com/storage/01c9cb3e1a4c90da6685700da863f0ce
- Group: Hindi
- Stream: https://tvsen7.aynaott.com/TaazaTV/index.m3u8?e=1784102596&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=494643e330e44e6ef06dc35ccda0ac7c
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Dhinchaak
- EXTINF: #EXTINF:-1 tvg-id="353f1b20-3f65-4477-8251-6c3c58a3a12e" tvg-name="Dhinchaak" tvg-logo="https://s3.aynaott.com/storage/f4edcca7247bbb4a263a51d7ebb82282" group-title="Hindi",Dhinchaak
- tvg-name: Dhinchaak
- tvg-id: 353f1b20-3f65-4477-8251-6c3c58a3a12e
- Logo: https://s3.aynaott.com/storage/f4edcca7247bbb4a263a51d7ebb82282
- Group: Hindi
- Stream: https://tvsen6.aynaott.com/a2cKGQtB/index.m3u8?e=1784102597&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=18f202477e23fba0f1d6d5e94ac5c4f3
- Tier: STRONG (3/3 passed)
- Average latency: 0.813s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Hindi Movie Classic 24
- EXTINF: #EXTINF:-1 tvg-id="4d5c3f29-c835-4920-8fa0-c0bafeaa31ed" tvg-name="Hindi Movie Classic 24" tvg-logo="https://s3.aynaott.com/storage/3132515182ec50091b496fe515564084" group-title="Hindi",Hindi Movie Classic 24
- tvg-name: Hindi Movie Classic 24
- tvg-id: 4d5c3f29-c835-4920-8fa0-c0bafeaa31ed
- Logo: https://s3.aynaott.com/storage/3132515182ec50091b496fe515564084
- Group: Hindi
- Stream: https://vods2.aynaott.com/hindimovies/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.823s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Manoranjan TV
- EXTINF: #EXTINF:-1 tvg-id="960d0db1-3409-49b7-87da-61fe83fa2d8b" tvg-name="Manoranjan TV" tvg-logo="https://s3.aynaott.com/storage/1a62a70103bac9999411a72b8a8b7ccc" group-title="Hindi",Manoranjan TV
- tvg-name: Manoranjan TV
- tvg-id: 960d0db1-3409-49b7-87da-61fe83fa2d8b
- Logo: https://s3.aynaott.com/storage/1a62a70103bac9999411a72b8a8b7ccc
- Group: Hindi
- Stream: https://tvsen6.aynaott.com/vhu6qz5Nsd/index.m3u8?e=1784102598&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=a7992b8a768b673dd9befef8df89c6e8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## TBS
- EXTINF: #EXTINF:-1 tvg-id="a1c8c162-0892-444b-8e84-0d62b9aa69f6" tvg-name="TBS" tvg-logo="https://s3.aynaott.com/storage/45a768728c7514ba59d1a0ccf806e222" group-title="English",TBS
- tvg-name: TBS
- tvg-id: a1c8c162-0892-444b-8e84-0d62b9aa69f6
- Logo: https://s3.aynaott.com/storage/45a768728c7514ba59d1a0ccf806e222
- Group: English
- Stream: https://cdntv.tbs.seoul.kr/tbs/tbs_tv_web.smil/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.61s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Court TV
- EXTINF: #EXTINF:-1 tvg-id="7d81cb6f-d9f2-4d87-adf3-84e6fcc65983" tvg-name="Court TV" tvg-logo="https://s3.aynaott.com/storage/7deacf82c7f75cf7aaee5e0935c3d2c8" group-title="English",Court TV
- tvg-name: Court TV
- tvg-id: 7d81cb6f-d9f2-4d87-adf3-84e6fcc65983
- Logo: https://s3.aynaott.com/storage/7deacf82c7f75cf7aaee5e0935c3d2c8
- Group: English
- Stream: https://cdn-uw2-prod.tsv2.amagi.tv/linear/amg01438-ewscrippscompan-courttv-tablo/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.459s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Adventure Earth
- EXTINF: #EXTINF:-1 tvg-id="6db89c8a-a26b-47fe-8643-6f2abd219ab4" tvg-name="Adventure Earth" tvg-logo="https://s3.aynaott.com/storage/13c04e44967d653c70eac9670b47fa5d" group-title="English",Adventure Earth
- tvg-name: Adventure Earth
- tvg-id: 6db89c8a-a26b-47fe-8643-6f2abd219ab4
- Logo: https://s3.aynaott.com/storage/13c04e44967d653c70eac9670b47fa5d
- Group: English
- Stream: https://autentic-adventure-earth-1-eu.rakuten.wurl.tv/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.06s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## CMAC TV
- EXTINF: #EXTINF:-1 tvg-id="00d97c7a-dda7-410e-9081-8b0e5b51e1f0" tvg-name="CMAC TV" tvg-logo="https://s3.aynaott.com/storage/14a329b450239b9a4beaa4953c33367b" group-title="English",CMAC TV
- tvg-name: CMAC TV
- tvg-id: 00d97c7a-dda7-410e-9081-8b0e5b51e1f0
- Logo: https://s3.aynaott.com/storage/14a329b450239b9a4beaa4953c33367b
- Group: English
- Stream: https://reflect-vod-cmac.cablecast.tv/live-11/live/stream-2/live.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## CGTN Docu
- EXTINF: #EXTINF:-1 tvg-id="8077a601-7b7f-4e58-88bd-7370c25d7001" tvg-name="CGTN Docu" tvg-logo="https://s3.aynaott.com/storage/319020b844885cbabcd34e3f2f84d283" group-title="English",CGTN Docu
- tvg-name: CGTN Docu
- tvg-id: 8077a601-7b7f-4e58-88bd-7370c25d7001
- Logo: https://s3.aynaott.com/storage/319020b844885cbabcd34e3f2f84d283
- Group: English
- Stream: https://tvsen6.aynaott.com/cgtnDocumentary/index.m3u8?e=1784102601&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=e219182793529f01b10009fa276c071e
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Persiana Korea
- EXTINF: #EXTINF:-1 tvg-id="25059629-bb42-48d2-bcbc-8aa5c14e7f85" tvg-name="Persiana Korea" tvg-logo="https://s3.aynaott.com/storage/f24e50516ccf6b3e94a4ca749ccb3533" group-title="English",Persiana Korea
- tvg-name: Persiana Korea
- tvg-id: 25059629-bb42-48d2-bcbc-8aa5c14e7f85
- Logo: https://s3.aynaott.com/storage/f24e50516ccf6b3e94a4ca749ccb3533
- Group: English
- Stream: https://korhls.persiana.live/hls/stream.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.325s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## World War TV
- EXTINF: #EXTINF:-1 tvg-id="b2598ee7-734c-4265-9d9a-82ec8e1100e9" tvg-name="World War TV" tvg-logo="https://s3.aynaott.com/storage/1e7dc35fdb26ce3aca17b41fae1aa56f" group-title="English",World War TV
- tvg-name: World War TV
- tvg-id: b2598ee7-734c-4265-9d9a-82ec8e1100e9
- Logo: https://s3.aynaott.com/storage/1e7dc35fdb26ce3aca17b41fae1aa56f
- Group: English
- Stream: https://aenetworks-worldwartv-rakuten.amagi.tv/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.426s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## AXS
- EXTINF: #EXTINF:-1 tvg-id="2f6357b3-11db-4fc3-aa84-ad1d48ee8526" tvg-name="AXS" tvg-logo="https://s3.aynaott.com/storage/56d2c21362152b678998094f1c670dd5" group-title="English",AXS
- tvg-name: AXS
- tvg-id: 2f6357b3-11db-4fc3-aa84-ad1d48ee8526
- Logo: https://s3.aynaott.com/storage/56d2c21362152b678998094f1c670dd5
- Group: English
- Stream: https://tvsen6.aynaott.com/axs/index.m3u8?e=1784102603&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=5b48c4a7bd1890ccb2bba27e4471f1db
- Tier: STRONG (3/3 passed)
- Average latency: 0.812s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## InTravel
- EXTINF: #EXTINF:-1 tvg-id="bb4763ad-ff05-4aae-92f0-daa668de5231" tvg-name="InTravel" tvg-logo="https://s3.aynaott.com/storage/b35e9c1bcde3e6876892a22f91a9c4b5" group-title="English",InTravel
- tvg-name: InTravel
- tvg-id: bb4763ad-ff05-4aae-92f0-daa668de5231
- Logo: https://s3.aynaott.com/storage/b35e9c1bcde3e6876892a22f91a9c4b5
- Group: English
- Stream: https://amg00861-amg00861c10-rakuten-uk-3152.playouts.now.amagi.tv/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.078s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Power Turk
- EXTINF: #EXTINF:-1 tvg-id="bdf309a5-d732-45d8-989a-5ad5defd0224" tvg-name="Power Turk" tvg-logo="https://s3.aynaott.com/storage/c4f27e64c99b50629e7021b99ac9387a" group-title="English",Power Turk
- tvg-name: Power Turk
- tvg-id: bdf309a5-d732-45d8-989a-5ad5defd0224
- Logo: https://s3.aynaott.com/storage/c4f27e64c99b50629e7021b99ac9387a
- Group: English
- Stream: https://livetv.powerapp.com.tr/powerturkTV/powerturkhd.smil/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.497s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Cowboy Movie Channel
- EXTINF: #EXTINF:-1 tvg-id="fe98def1-6f32-4ff5-83df-ddc1531e7016" tvg-name="Cowboy Movie Channel" tvg-logo="https://s3.aynaott.com/storage/cb1ab052f5b733bbf600a7a8e3a1164b" group-title="English",Cowboy Movie Channel
- tvg-name: Cowboy Movie Channel
- tvg-id: fe98def1-6f32-4ff5-83df-ddc1531e7016
- Logo: https://s3.aynaott.com/storage/cb1ab052f5b733bbf600a7a8e3a1164b
- Group: English
- Stream: https://streams2.sofast.tv/sofastplayout/32eb332e-f644-46e5-ad91-e55ad80d14f7_0_HLS/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.176s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## 4k Travel
- EXTINF: #EXTINF:-1 tvg-id="7a0871d0-1a45-430c-b513-3bba8a9cf820" tvg-name="4k Travel" tvg-logo="https://s3.aynaott.com/storage/6ccc7357c3d8d35770732126dd819596" group-title="English",4k Travel
- tvg-name: 4k Travel
- tvg-id: 7a0871d0-1a45-430c-b513-3bba8a9cf820
- Logo: https://s3.aynaott.com/storage/6ccc7357c3d8d35770732126dd819596
- Group: English
- Stream: https://streams2.sofast.tv/sofastplayout/33c31ac4-51fa-46ae-afd0-0d1fe5e60a80_0_HLS/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.115s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Persiana Travel
- EXTINF: #EXTINF:-1 tvg-id="6587b33e-12f4-4f17-a37c-1a0955457ccb" tvg-name="Persiana Travel" tvg-logo="https://s3.aynaott.com/storage/be9b48d87dcd7711cac19c17d8e01b27" group-title="English",Persiana Travel
- tvg-name: Persiana Travel
- tvg-id: 6587b33e-12f4-4f17-a37c-1a0955457ccb
- Logo: https://s3.aynaott.com/storage/be9b48d87dcd7711cac19c17d8e01b27
- Group: English
- Stream: https://ptravelhls.persiana.live/hls/stream.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.343s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Travel XP
- EXTINF: #EXTINF:-1 tvg-id="22c31d4b-491c-4eca-ac07-e9b1f131f5fd" tvg-name="Travel XP" tvg-logo="https://s3.aynaott.com/storage/a676d2f5ddf6e5f978b3d51876dceecf" group-title="English",Travel XP
- tvg-name: Travel XP
- tvg-id: 22c31d4b-491c-4eca-ac07-e9b1f131f5fd
- Logo: https://s3.aynaott.com/storage/a676d2f5ddf6e5f978b3d51876dceecf
- Group: English
- Stream: https://27c980761ff9437d929e64647afe183a.mediatailor.us-east-1.amazonaws.com/v1/master/44f73ba4d03e9607dcd9bebdcb8494d86964f1d8/RakutenTV-eu_TravelXP/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.178s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Travel Channel
- EXTINF: #EXTINF:-1 tvg-id="b32b87d2-828c-48e2-b32c-eec0ed92b1a5" tvg-name="Travel Channel" tvg-logo="https://s3.aynaott.com/storage/a7f87f1e71905ee14429ed26abd29b2a" group-title="English",Travel Channel
- tvg-name: Travel Channel
- tvg-id: b32b87d2-828c-48e2-b32c-eec0ed92b1a5
- Logo: https://s3.aynaott.com/storage/a7f87f1e71905ee14429ed26abd29b2a
- Group: English
- Stream: https://tvsen6.aynaott.com/travelxp/index.m3u8?e=1784102608&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=2d204479cea4c71c2290102ae4d75ea1
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Action Hollywood Movies
- EXTINF: #EXTINF:-1 tvg-id="f1acb290-c4c1-4010-8226-3f88b203c79c" tvg-name="Action Hollywood Movies" tvg-logo="https://s3.aynaott.com/storage/baef6dd41c3ee6fabbb59bb8403cc1eb" group-title="English",Action Hollywood Movies
- tvg-name: Action Hollywood Movies
- tvg-id: f1acb290-c4c1-4010-8226-3f88b203c79c
- Logo: https://s3.aynaott.com/storage/baef6dd41c3ee6fabbb59bb8403cc1eb
- Group: English
- Stream: https://cdn-apse1-prod.tsv2.amagi.tv/linear/amg01076-lightningintern-actionhollywood-samsungnz/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.752s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Movie Sphere
- EXTINF: #EXTINF:-1 tvg-id="e061189b-415d-4241-b0ab-7077924c6775" tvg-name="Movie Sphere" tvg-logo="https://s3.aynaott.com/storage/4d343b446b1e7164bb7239bbe822a570" group-title="English",Movie Sphere
- tvg-name: Movie Sphere
- tvg-id: e061189b-415d-4241-b0ab-7077924c6775
- Logo: https://s3.aynaott.com/storage/4d343b446b1e7164bb7239bbe822a570
- Group: English
- Stream: https://moviesphereuk-samsunguk.amagi.tv/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.144s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## MTV
- EXTINF: #EXTINF:-1 tvg-id="b4584eb3-f1da-4f1c-ac26-f547598ec2ed" tvg-name="MTV" tvg-logo="https://s3.aynaott.com/storage/c0bfcdb40393eb5824907adaaa63a653" group-title="English",MTV
- tvg-name: MTV
- tvg-id: b4584eb3-f1da-4f1c-ac26-f547598ec2ed
- Logo: https://s3.aynaott.com/storage/c0bfcdb40393eb5824907adaaa63a653
- Group: English
- Stream: https://tvsen6.aynaott.com/mtv/index.m3u8?e=1784102610&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=b99f4b905260714794250d1410a936a2
- Tier: STRONG (3/3 passed)
- Average latency: 0.81s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Wild TV
- EXTINF: #EXTINF:-1 tvg-id="ae2febd5-b25c-4977-a117-fc4fadcc44f6" tvg-name="Wild TV" tvg-logo="https://s3.aynaott.com/storage/597c839e577e81813e44812cedc50892" group-title="English",Wild TV
- tvg-name: Wild TV
- tvg-id: ae2febd5-b25c-4977-a117-fc4fadcc44f6
- Logo: https://s3.aynaott.com/storage/597c839e577e81813e44812cedc50892
- Group: English
- Stream: https://dfhsahpa45kk2.cloudfront.net/scheduler/scheduleMaster/476.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.103s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## AMC TV
- EXTINF: #EXTINF:-1 tvg-id="a5e00efc-bb52-4e9f-9726-a256ffbf7397" tvg-name="AMC TV" tvg-logo="https://s3.aynaott.com/storage/5522b7ef736d7f4e7f80ac6325dce821" group-title="English",AMC TV
- tvg-name: AMC TV
- tvg-id: a5e00efc-bb52-4e9f-9726-a256ffbf7397
- Logo: https://s3.aynaott.com/storage/5522b7ef736d7f4e7f80ac6325dce821
- Group: English
- Stream: https://tvsen6.aynaott.com/amc/index.m3u8?e=1784102611&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=ea6c08b4d5db4f78b5d801f40610e3e0
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Nat Geo TV
- EXTINF: #EXTINF:-1 tvg-id="f79543b0-41ab-433f-8bfc-53d6bba16399" tvg-name="Nat Geo TV" tvg-logo="https://s3.aynaott.com/storage/2dce8297266bbc9c235c27119f914e1b" group-title="English",Nat Geo TV
- tvg-name: Nat Geo TV
- tvg-id: f79543b0-41ab-433f-8bfc-53d6bba16399
- Logo: https://s3.aynaott.com/storage/2dce8297266bbc9c235c27119f914e1b
- Group: English
- Stream: https://tvsen6.aynaott.com/natgeo/index.m3u8?e=1784102611&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=be23b688e0d8482e77b3a038a220a900
- Tier: WEAK (2/3 passed)
- Average latency: 0.539s
- Probe results: http_404, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Animal Planet HD
- EXTINF: #EXTINF:-1 tvg-id="fb4c9119-ad73-4e37-8091-b26126d200b9" tvg-name="Animal Planet HD" tvg-logo="https://s3.aynaott.com/storage/18d95033c5d53fc3b159141a842fdeac" group-title="English",Animal Planet HD
- tvg-name: Animal Planet HD
- tvg-id: fb4c9119-ad73-4e37-8091-b26126d200b9
- Logo: https://s3.aynaott.com/storage/18d95033c5d53fc3b159141a842fdeac
- Group: English
- Stream: https://tiger-hub.vercel.app@vodzong.mjunoon.tv:8087/streamtest/Animal-Planet-158-3/playlist.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: embedded_url_credentials_blocked, embedded_url_credentials_blocked, embedded_url_credentials_blocked
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## HBO
- EXTINF: #EXTINF:-1 tvg-id="1124edfa-0c73-4389-8c8c-988b8ae65460" tvg-name="HBO" tvg-logo="https://s3.aynaott.com/storage/4a1291716680b5c095d33e106337bb04" group-title="English",HBO
- tvg-name: HBO
- tvg-id: 1124edfa-0c73-4389-8c8c-988b8ae65460
- Logo: https://s3.aynaott.com/storage/4a1291716680b5c095d33e106337bb04
- Group: English
- Stream: https://tvsen5.aynaott.com/MehaSAh6/index.m3u8?e=1784102613&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=63800af70a1a86c816985ecf6e9de82f
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## HBO 2
- EXTINF: #EXTINF:-1 tvg-id="4804c4fb-4d32-4a91-88e2-fa6d0798f6a5" tvg-name="HBO 2" tvg-logo="https://s3.aynaott.com/storage/b64c028d8c0895ed81f3201d5979f7ba" group-title="English",HBO 2
- tvg-name: HBO 2
- tvg-id: 4804c4fb-4d32-4a91-88e2-fa6d0798f6a5
- Logo: https://s3.aynaott.com/storage/b64c028d8c0895ed81f3201d5979f7ba
- Group: English
- Stream: https://tvsen7.aynaott.com/hbo2/index.m3u8?e=1784102613&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=40fc8084b5fc57624decaf17689aa4e3
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## EPIX TV
- EXTINF: #EXTINF:-1 tvg-id="5b8f4aa1-7073-45c2-8d3d-9309db02d2d7" tvg-name="EPIX TV" tvg-logo="https://s3.aynaott.com/storage/c0b0c986890a8c88c3566d93e18cada6" group-title="English",EPIX TV
- tvg-name: EPIX TV
- tvg-id: 5b8f4aa1-7073-45c2-8d3d-9309db02d2d7
- Logo: https://s3.aynaott.com/storage/c0b0c986890a8c88c3566d93e18cada6
- Group: English
- Stream: https://tvsen7.aynaott.com/epix/index.m3u8?e=1784102614&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=59a2e109d32014e09775390d135382f5
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## HGTV
- EXTINF: #EXTINF:-1 tvg-id="472766de-e0af-4cf3-89b4-31390bbe0942" tvg-name="HGTV" tvg-logo="https://s3.aynaott.com/storage/be15ed692e22ad4b7dcb9d7251ce32a6" group-title="English",HGTV
- tvg-name: HGTV
- tvg-id: 472766de-e0af-4cf3-89b4-31390bbe0942
- Logo: https://s3.aynaott.com/storage/be15ed692e22ad4b7dcb9d7251ce32a6
- Group: English
- Stream: https://tvsen7.aynaott.com/hgtv/index.m3u8?e=1784102615&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=1314fc6868b96607d2b88ebf38af1736
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Rakuten Movies
- EXTINF: #EXTINF:-1 tvg-id="61b39e9d-7b21-414a-8050-a6d8cf68363b" tvg-name="Rakuten Movies" tvg-logo="https://s3.aynaott.com/storage/22af43810a37af9a151f1e0a23adde63" group-title="English",Rakuten Movies
- tvg-name: Rakuten Movies
- tvg-id: 61b39e9d-7b21-414a-8050-a6d8cf68363b
- Logo: https://s3.aynaott.com/storage/22af43810a37af9a151f1e0a23adde63
- Group: English
- Stream: https://0145451975a64b35866170fd2e8fa486.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-5987/master.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## CBS TV
- EXTINF: #EXTINF:-1 tvg-id="18a1811e-58b0-474a-9dde-00c3f6140749" tvg-name="CBS TV" tvg-logo="https://s3.aynaott.com/storage/41536a676b99c1996efbccd8f65df42b" group-title="English",CBS TV
- tvg-name: CBS TV
- tvg-id: 18a1811e-58b0-474a-9dde-00c3f6140749
- Logo: https://s3.aynaott.com/storage/41536a676b99c1996efbccd8f65df42b
- Group: English
- Stream: https://tvsen7.aynaott.com/cbs/index.m3u8?e=1784102616&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=090e7d0dc284e7ec6ad993c1a8c9fc18
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## USA TV
- EXTINF: #EXTINF:-1 tvg-id="f6f1a6ed-4629-4010-b50d-13fa4dd9a575" tvg-name="   	 USA TV" tvg-logo="https://s3.aynaott.com/storage/376b8483457b06dbc5b7b7b327a21ac6" group-title="English",   	 USA TV
- tvg-name:    	 USA TV
- tvg-id: f6f1a6ed-4629-4010-b50d-13fa4dd9a575
- Logo: https://s3.aynaott.com/storage/376b8483457b06dbc5b7b7b327a21ac6
- Group: English
- Stream: https://tvsen6.aynaott.com/usa/index.m3u8?e=1784102617&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=3859c38f5a35c0c3d95b5244f5e393d4
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## FX TV
- EXTINF: #EXTINF:-1 tvg-id="d4175eaa-ec06-43fc-a022-cfd5432e31b9" tvg-name="FX TV" tvg-logo="https://s3.aynaott.com/storage/f403cc315ca6269c5fcbf1875c95d329" group-title="English",FX TV
- tvg-name: FX TV
- tvg-id: d4175eaa-ec06-43fc-a022-cfd5432e31b9
- Logo: https://s3.aynaott.com/storage/f403cc315ca6269c5fcbf1875c95d329
- Group: English
- Stream: https://tvsen7.aynaott.com/fx/index.m3u8?e=1784102617&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=fd5a4237c19f16cb306dcfd4e312ad23
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## pix 11
- EXTINF: #EXTINF:-1 tvg-id="a5963ff0-36c4-4a1f-b8ce-5356c890a859" tvg-name="pix 11" tvg-logo="https://s3.aynaott.com/storage/294b72dc2ca7b74ab3312059728cab22" group-title="English",pix 11
- tvg-name: pix 11
- tvg-id: a5963ff0-36c4-4a1f-b8ce-5356c890a859
- Logo: https://s3.aynaott.com/storage/294b72dc2ca7b74ab3312059728cab22
- Group: English
- Stream: https://tvsen6.aynaott.com/pix11/index.m3u8?e=1784102618&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=a0dee7e79b0bdfa720434250b5fa6240
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## YTV
- EXTINF: #EXTINF:-1 tvg-id="7c972a23-cee8-47f0-b61a-ac15d57002e4" tvg-name="YTV" tvg-logo="https://s3.aynaott.com/storage/d79d89851faee0823a1f2bed1a96e84d" group-title="English",YTV
- tvg-name: YTV
- tvg-id: 7c972a23-cee8-47f0-b61a-ac15d57002e4
- Logo: https://s3.aynaott.com/storage/d79d89851faee0823a1f2bed1a96e84d
- Group: English
- Stream: https://tvsen6.aynaott.com/ytv/index.m3u8?e=1784102618&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=984e9148885e8c2f8cc1fbbf456eaa27
- Tier: STRONG (3/3 passed)
- Average latency: 0.81s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## BRAVO
- EXTINF: #EXTINF:-1 tvg-id="edebdbdf-3290-42e7-8cda-cc8584cb1c32" tvg-name="BRAVO" tvg-logo="https://s3.aynaott.com/storage/7604a2c87620363fce86b73731b8035d" group-title="English",BRAVO
- tvg-name: BRAVO
- tvg-id: edebdbdf-3290-42e7-8cda-cc8584cb1c32
- Logo: https://s3.aynaott.com/storage/7604a2c87620363fce86b73731b8035d
- Group: English
- Stream: https://tvsen7.aynaott.com/bravo/index.m3u8?e=1784102619&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=3b78032bd928888aede14d2a4c6d4232
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## COOKING TV
- EXTINF: #EXTINF:-1 tvg-id="f3b88c27-c0ed-4a0b-a5fd-05cd9ab80a01" tvg-name="COOKING TV" tvg-logo="https://s3.aynaott.com/storage/bf9792dc04cace6a25407b6304a35046" group-title="English",COOKING TV
- tvg-name: COOKING TV
- tvg-id: f3b88c27-c0ed-4a0b-a5fd-05cd9ab80a01
- Logo: https://s3.aynaott.com/storage/bf9792dc04cace6a25407b6304a35046
- Group: English
- Stream: https://tvsen7.aynaott.com/cooking/index.m3u8?e=1784102620&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=5b879064b7a6da5ae5e100c1f71ad522
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## TLC HD
- EXTINF: #EXTINF:-1 tvg-id="63db4c23-d199-4be6-90a0-d46742c7d53e" tvg-name="TLC HD" tvg-logo="https://s3.aynaott.com/storage/ba3c9fa1144bc65322f8ae3a1bb69cc9" group-title="English",TLC HD
- tvg-name: TLC HD
- tvg-id: 63db4c23-d199-4be6-90a0-d46742c7d53e
- Logo: https://s3.aynaott.com/storage/ba3c9fa1144bc65322f8ae3a1bb69cc9
- Group: English
- Stream: https://tvsen6.aynaott.com/tlc_hd/index.m3u8?e=1784102621&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=032b2c039214b5eb81d1d06aac66a512
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## COMEDY CENTRAL
- EXTINF: #EXTINF:-1 tvg-id="26689f92-263e-417b-bdc3-fef8f7eb7fa5" tvg-name="COMEDY CENTRAL" tvg-logo="https://s3.aynaott.com/storage/211d55de947bdf03f5c18b7e30e0d98b" group-title="English",COMEDY CENTRAL
- tvg-name: COMEDY CENTRAL
- tvg-id: 26689f92-263e-417b-bdc3-fef8f7eb7fa5
- Logo: https://s3.aynaott.com/storage/211d55de947bdf03f5c18b7e30e0d98b
- Group: English
- Stream: https://tvsen7.aynaott.com/comedycentral/index.m3u8?e=1784102621&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=27fa1c9d3a8441fe7c5b8c05a081c9b5
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Food Network
- EXTINF: #EXTINF:-1 tvg-id="98cbc702-3ebe-45bf-be48-0b5bd0957baf" tvg-name="Food Network" tvg-logo="https://s3.aynaott.com/storage/582675c375dfa47c2d66e6639fcd2eac" group-title="English",Food Network
- tvg-name: Food Network
- tvg-id: 98cbc702-3ebe-45bf-be48-0b5bd0957baf
- Logo: https://s3.aynaott.com/storage/582675c375dfa47c2d66e6639fcd2eac
- Group: English
- Stream: https://tvsen6.aynaott.com/foodnetwork/index.m3u8?e=1784102622&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=dabd0667017770543635be4bb1f63c22
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## LAFF TV
- EXTINF: #EXTINF:-1 tvg-id="02deb7af-2139-41ec-96af-3f805a168021" tvg-name="LAFF TV" tvg-logo="https://s3.aynaott.com/storage/ac4e2fb2e4eccd7417e5cc5b5a733369" group-title="English",LAFF TV
- tvg-name: LAFF TV
- tvg-id: 02deb7af-2139-41ec-96af-3f805a168021
- Logo: https://s3.aynaott.com/storage/ac4e2fb2e4eccd7417e5cc5b5a733369
- Group: English
- Stream: https://tvsen7.aynaott.com/laff/index.m3u8?e=1784102623&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=faf783961c7c677ea0d1dfef140ad3ca
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## SYFY TV
- EXTINF: #EXTINF:-1 tvg-id="979764c3-92a0-46d0-9408-a3d458fc761e" tvg-name="SYFY TV" tvg-logo="https://s3.aynaott.com/storage/addd5f3c52326489e02df9aa14bb4ea5" group-title="English",SYFY TV
- tvg-name: SYFY TV
- tvg-id: 979764c3-92a0-46d0-9408-a3d458fc761e
- Logo: https://s3.aynaott.com/storage/addd5f3c52326489e02df9aa14bb4ea5
- Group: English
- Stream: https://tvsen7.aynaott.com/syfy/index.m3u8?e=1784102623&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=5e174d1f2948823df1ef557767e4aa8d
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## RDS Social TV
- EXTINF: #EXTINF:-1 tvg-id="fc4dfffa-ceff-404f-bf3b-1de7c6771ae5" tvg-name="RDS Social TV" tvg-logo="https://s3.aynaott.com/storage/f1fbcbc6cd325f5324eabb3bc733584e" group-title="English",RDS Social TV
- tvg-name: RDS Social TV
- tvg-id: fc4dfffa-ceff-404f-bf3b-1de7c6771ae5
- Logo: https://s3.aynaott.com/storage/f1fbcbc6cd325f5324eabb3bc733584e
- Group: English
- Stream: https://tvsen6.aynaott.com/RDSSocialTV/index.m3u8?e=1784102624&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=1ac300264468f2f6fe391b1cac109e95
- Tier: STRONG (3/3 passed)
- Average latency: 0.816s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## OAN
- EXTINF: #EXTINF:-1 tvg-id="b1a47b97-b4eb-4462-8faa-65f5207a3506" tvg-name="OAN " tvg-logo="https://s3.aynaott.com/storage/73820738ff3902737f987eb34612b26d" group-title="English",OAN
- tvg-name: OAN 
- tvg-id: b1a47b97-b4eb-4462-8faa-65f5207a3506
- Logo: https://s3.aynaott.com/storage/73820738ff3902737f987eb34612b26d
- Group: English
- Stream: https://a-cdn.klowdtv.com/live1/oan_720p/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.114s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TAQBEER
- EXTINF: #EXTINF:-1 tvg-id="8846b2aa-7f7f-4d5e-965e-42bed0fdf092" tvg-name="TAQBEER" tvg-logo="https://s3.aynaott.com/storage/5b8848e0ec2d5cd133fadef42317dec5" group-title="Religious",TAQBEER
- tvg-name: TAQBEER
- tvg-id: 8846b2aa-7f7f-4d5e-965e-42bed0fdf092
- Logo: https://s3.aynaott.com/storage/5b8848e0ec2d5cd133fadef42317dec5
- Group: Religious
- Stream: https://tvsen7.aynaott.com/takbeer/index.m3u8?e=1784102625&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=81782f6025584e79ffd591d834ff3fb0
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Eman Channel
- EXTINF: #EXTINF:-1 tvg-id="9feb93f4-0ffa-4877-b619-0870644562c4" tvg-name="Eman Channel" tvg-logo="https://s3.aynaott.com/storage/09d759c7bb93fa3fb76014c8936201ce" group-title="Religious",Eman Channel
- tvg-name: Eman Channel
- tvg-id: 9feb93f4-0ffa-4877-b619-0870644562c4
- Logo: https://s3.aynaott.com/storage/09d759c7bb93fa3fb76014c8936201ce
- Group: Religious
- Stream: https://tvsen6.aynaott.com/eman/index.m3u8?e=1784102626&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=ac68781519dc02fa881bb036e27720d6
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Deen TV
- EXTINF: #EXTINF:-1 tvg-id="72e3bc27-72a7-4c93-8953-66218fa7c51d" tvg-name="Deen TV" tvg-logo="https://s3.aynaott.com/storage/66ac3ae1e56001353b69bb5f63ebcc6e" group-title="Religious",Deen TV
- tvg-name: Deen TV
- tvg-id: 72e3bc27-72a7-4c93-8953-66218fa7c51d
- Logo: https://s3.aynaott.com/storage/66ac3ae1e56001353b69bb5f63ebcc6e
- Group: Religious
- Stream: https://tvsen7.aynaott.com/deen/index.m3u8?e=1784102626&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=0e3dce4bf23e1ea8b102191022c0dfcc
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Channel Win
- EXTINF: #EXTINF:-1 tvg-id="9b1539aa-d73b-4310-8809-d44b37995e6d" tvg-name="Channel Win" tvg-logo="https://s3.aynaott.com/storage/3458d0d9097a8283a94a13374bcbf5c7" group-title="Religious",Channel Win
- tvg-name: Channel Win
- tvg-id: 9b1539aa-d73b-4310-8809-d44b37995e6d
- Logo: https://s3.aynaott.com/storage/3458d0d9097a8283a94a13374bcbf5c7
- Group: Religious
- Stream: https://cdn-4.pishow.tv/live/229/master.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Peace TV Urdu HD
- EXTINF: #EXTINF:-1 tvg-id="dd837351-ae92-4ce1-b5d4-1ceece83accf" tvg-name="Peace TV Urdu HD" tvg-logo="https://s3.aynaott.com/storage/5442b2655aca6398b26ba539f396565a" group-title="Religious",Peace TV Urdu HD
- tvg-name: Peace TV Urdu HD
- tvg-id: dd837351-ae92-4ce1-b5d4-1ceece83accf
- Logo: https://s3.aynaott.com/storage/5442b2655aca6398b26ba539f396565a
- Group: Religious
- Stream: https://tvsen6.aynaott.com/PeaceTVUrduHD/index.m3u8?e=1784102628&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=7cf820bc700fe8ed9e8b0084f0c6f84b
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## RTV Islam
- EXTINF: #EXTINF:-1 tvg-id="596e39ca-a957-4029-bbc6-55e89dc5d4d4" tvg-name="RTV Islam" tvg-logo="https://s3.aynaott.com/storage/f00eda9194eb13e8ef1d1387889173bf" group-title="Religious",RTV Islam
- tvg-name: RTV Islam
- tvg-id: 596e39ca-a957-4029-bbc6-55e89dc5d4d4
- Logo: https://s3.aynaott.com/storage/f00eda9194eb13e8ef1d1387889173bf
- Group: Religious
- Stream: https://protokolldns.xyz/rtvislamweb554/index.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Islam TV
- EXTINF: #EXTINF:-1 tvg-id="f6096a6f-9891-4bfc-98d8-ea20ea1388fe" tvg-name="Islam TV" tvg-logo="https://s3.aynaott.com/storage/5e74c3498e10b3cd2dadfe676681d387" group-title="Religious",Islam TV
- tvg-name: Islam TV
- tvg-id: f6096a6f-9891-4bfc-98d8-ea20ea1388fe
- Logo: https://s3.aynaott.com/storage/5e74c3498e10b3cd2dadfe676681d387
- Group: Religious
- Stream: https://tvsen6.aynaott.com/islam/index.m3u8?e=1784102629&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=08e8a8df941b53b9792355f81b43937e
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Discover Pikstan
- EXTINF: #EXTINF:-1 tvg-id="0158eec7-6eb2-4dac-83ac-78da727c3134" tvg-name="Discover Pikstan" tvg-logo="https://s3.aynaott.com/storage/1b9208802bbf0cc01f1e8319b0ec633d" group-title="Weather",Discover Pikstan
- tvg-name: Discover Pikstan
- tvg-id: 0158eec7-6eb2-4dac-83ac-78da727c3134
- Logo: https://s3.aynaott.com/storage/1b9208802bbf0cc01f1e8319b0ec633d
- Group: Weather
- Stream: https://livecdn.live247stream.com/discoverpakistan/web/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.321s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sangeet Bangla
- EXTINF: #EXTINF:-1 tvg-id="75412270-ce20-4376-8e7f-21fc76f84ed4" tvg-name="Sangeet Bangla" tvg-logo="https://s3.aynaott.com/storage/80424ce0682e14e7d51e28de33d5f380" group-title="Music",Sangeet Bangla
- tvg-name: Sangeet Bangla
- tvg-id: 75412270-ce20-4376-8e7f-21fc76f84ed4
- Logo: https://s3.aynaott.com/storage/80424ce0682e14e7d51e28de33d5f380
- Group: Music
- Stream: https://tvsen6.aynaott.com/hT5jHczt/index.m3u8?e=1784102630&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=36c90e8e5a1cee8374378d93fb7c4971
- Tier: STRONG (3/3 passed)
- Average latency: 0.816s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Geo ENT
- EXTINF: #EXTINF:-1 tvg-id="edc93090-78ee-4af8-9d81-8c4a70ae632d" tvg-name="Geo ENT" tvg-logo="https://s3.aynaott.com/storage/e0d54d73e6b9cf211cd760650467e596" group-title="Urdhu",Geo ENT
- tvg-name: Geo ENT
- tvg-id: edc93090-78ee-4af8-9d81-8c4a70ae632d
- Logo: https://s3.aynaott.com/storage/e0d54d73e6b9cf211cd760650467e596
- Group: Urdhu
- Stream: https://jk3lz82elw79-hls-live.5centscdn.com/harPalGeo/955ad3298db330b5ee880c2c9e6f23a0.sdp/playlist.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Khushboo
- EXTINF: #EXTINF:-1 tvg-id="dc4a5da2-9423-4c3a-ac8e-62086ff7b6f1" tvg-name="Khushboo" tvg-logo="https://s3.aynaott.com/storage/d90eb718a6674494d2dac28e1d96bf44" group-title="Indian Bangla",Khushboo
- tvg-name: Khushboo
- tvg-id: dc4a5da2-9423-4c3a-ac8e-62086ff7b6f1
- Logo: https://s3.aynaott.com/storage/d90eb718a6674494d2dac28e1d96bf44
- Group: Indian Bangla
- Stream: https://tvsen6.aynaott.com/mzwbzfZ4/index.m3u8?e=1784102631&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=98108f8c82a0dc91e30e52fe77713a09
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Republic Bangla
- EXTINF: #EXTINF:-1 tvg-id="7141c05b-97cd-4dd1-9584-423c7a5ce13d" tvg-name="Republic Bangla" tvg-logo="https://s3.aynaott.com/storage/18cb20e8e53eb27249c62d3aedf51241" group-title="Indian Bangla",Republic Bangla
- tvg-name: Republic Bangla
- tvg-id: 7141c05b-97cd-4dd1-9584-423c7a5ce13d
- Logo: https://s3.aynaott.com/storage/18cb20e8e53eb27249c62d3aedf51241
- Group: Indian Bangla
- Stream: https://tvsen5.aynaott.com/qRHda6ax/index.m3u8?e=1784102632&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=f74b592fbf23b79d3f770baf76fefd5d
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## TV9 Bangla
- EXTINF: #EXTINF:-1 tvg-id="4b351549-878b-4f99-88ed-a50e7a4aa84b" tvg-name="TV9 Bangla" tvg-logo="https://s3.aynaott.com/storage/7b93f6be496c9fd25769b09970180c4c" group-title="Indian Bangla",TV9 Bangla
- tvg-name: TV9 Bangla
- tvg-id: 4b351549-878b-4f99-88ed-a50e7a4aa84b
- Logo: https://s3.aynaott.com/storage/7b93f6be496c9fd25769b09970180c4c
- Group: Indian Bangla
- Stream: https://dyjmyiv3bp2ez.cloudfront.net/pub-iotv9banaen8yq/liveabr/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.487s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee 24 Ghanta
- EXTINF: #EXTINF:-1 tvg-id="71b599fa-1284-46c3-a2de-9eaab38d74de" tvg-name="Zee 24 Ghanta" tvg-logo="https://s3.aynaott.com/storage/fea79ac5193dd9fb80aa1996f2adc1e2" group-title="Indian Bangla",Zee 24 Ghanta
- tvg-name: Zee 24 Ghanta
- tvg-id: 71b599fa-1284-46c3-a2de-9eaab38d74de
- Logo: https://s3.aynaott.com/storage/fea79ac5193dd9fb80aa1996f2adc1e2
- Group: Indian Bangla
- Stream: https://tvsen6.aynaott.com/DpPnXP9r/index.m3u8?e=1784102633&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=4dfe1eedcd3d06e8d4e5f73751abcf2a
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## kolkata TV
- EXTINF: #EXTINF:-1 tvg-id="262789f8-92af-4738-986c-c5deafeef997" tvg-name="kolkata TV" tvg-logo="https://s3.aynaott.com/storage/c355110e9cbebd89649a95f0f0fd77da" group-title="Indian Bangla",kolkata TV
- tvg-name: kolkata TV
- tvg-id: 262789f8-92af-4738-986c-c5deafeef997
- Logo: https://s3.aynaott.com/storage/c355110e9cbebd89649a95f0f0fd77da
- Group: Indian Bangla
- Stream: https://tvsen6.aynaott.com/kolkatatv/index.m3u8?e=1784102634&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=7dd61eff112afc871fa5ff030faacde9
- Tier: STRONG (3/3 passed)
- Average latency: 0.814s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Assam Talks
- EXTINF: #EXTINF:-1 tvg-id="f7ef6919-d8e1-42da-8f34-ddd3364c27c1" tvg-name="Assam Talks" tvg-logo="https://s3.aynaott.com/storage/e7d8cff366343b850d04a655c6fbf2ff" group-title="Indian Bangla",Assam Talks
- tvg-name: Assam Talks
- tvg-id: f7ef6919-d8e1-42da-8f34-ddd3364c27c1
- Logo: https://s3.aynaott.com/storage/e7d8cff366343b850d04a655c6fbf2ff
- Group: Indian Bangla
- Stream: https://tvsen7.aynaott.com/AssamTalks/index.m3u8?e=1784102635&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=c5ae931b66e2b3bb39f8dcc43ef2118d
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## R Plus
- EXTINF: #EXTINF:-1 tvg-id="8dc64f21-7dc8-4a41-a583-ddec9f112aeb" tvg-name="R Plus" tvg-logo="https://s3.aynaott.com/storage/9531f970bb7abf30ac2a48f40838c3a1" group-title="Indian Bangla",R Plus
- tvg-name: R Plus
- tvg-id: 8dc64f21-7dc8-4a41-a583-ddec9f112aeb
- Logo: https://s3.aynaott.com/storage/9531f970bb7abf30ac2a48f40838c3a1
- Group: Indian Bangla
- Stream: https://thelegitpro.in/pntv/rplusnews24x7/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.916s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## R Plus Gold
- EXTINF: #EXTINF:-1 tvg-id="28d6e51f-2e35-4c83-9f18-3cf2b8ad1b77" tvg-name="R Plus Gold" tvg-logo="https://s3.aynaott.com/storage/5a7f80e9417b452051a0e75db768e796" group-title="Indian Bangla",R Plus Gold
- tvg-name: R Plus Gold
- tvg-id: 28d6e51f-2e35-4c83-9f18-3cf2b8ad1b77
- Logo: https://s3.aynaott.com/storage/5a7f80e9417b452051a0e75db768e796
- Group: Indian Bangla
- Stream: https://tvsen6.aynaott.com/RplusGold/index.m3u8?e=1784102636&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=b861d971e5f250a869df24cffd35d888
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## News Time Bangla
- EXTINF: #EXTINF:-1 tvg-id="c8080032-034e-4f04-b1ee-0847a6e62a41" tvg-name="News Time Bangla" tvg-logo="https://s3.aynaott.com/storage/b051fa53014fff26dabf744955969810" group-title="Indian Bangla",News Time Bangla
- tvg-name: News Time Bangla
- tvg-id: c8080032-034e-4f04-b1ee-0847a6e62a41
- Logo: https://s3.aynaott.com/storage/b051fa53014fff26dabf744955969810
- Group: Indian Bangla
- Stream: https://tvsen6.aynaott.com/NewsTime/index.m3u8?e=1784102637&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=31255bb35aab8fb1f34e5e741754152c
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Rongeen TV
- EXTINF: #EXTINF:-1 tvg-id="791d2a93-1736-4114-852e-2331fa441799" tvg-name="Rongeen TV" tvg-logo="https://s3.aynaott.com/storage/296b530024a470f52313692636810e04" group-title="Indian Bangla",Rongeen TV
- tvg-name: Rongeen TV
- tvg-id: 791d2a93-1736-4114-852e-2331fa441799
- Logo: https://s3.aynaott.com/storage/296b530024a470f52313692636810e04
- Group: Indian Bangla
- Stream: https://server.thelegitpro.in/rongeentv/rongeentv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.912s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## DD Bangla
- EXTINF: #EXTINF:-1 tvg-id="8df44874-5511-4c78-a854-8ab6dd6861e5" tvg-name="DD Bangla" tvg-logo="https://s3.aynaott.com/storage/e5117c508d18adf0a3f2475eb1fd5a9d" group-title="Indian Bangla",DD Bangla
- tvg-name: DD Bangla
- tvg-id: 8df44874-5511-4c78-a854-8ab6dd6861e5
- Logo: https://s3.aynaott.com/storage/e5117c508d18adf0a3f2475eb1fd5a9d
- Group: Indian Bangla
- Stream: https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/7ff57cc9046b4c188b51a0d506f36e7f/index_3.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.123s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Enter 10 Bangla
- EXTINF: #EXTINF:-1 tvg-id="1092effd-ec5f-4842-a9eb-09db84a23415" tvg-name="Enter 10 Bangla" tvg-logo="https://s3.aynaott.com/storage/2b00567c538d392c8050124f0064c4a1" group-title="Indian Bangla",Enter 10 Bangla
- tvg-name: Enter 10 Bangla
- tvg-id: 1092effd-ec5f-4842-a9eb-09db84a23415
- Logo: https://s3.aynaott.com/storage/2b00567c538d392c8050124f0064c4a1
- Group: Indian Bangla
- Stream: https://live-bangla.akamaized.net/liveabr/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.265s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee Bangla Sonar
- EXTINF: #EXTINF:-1 tvg-id="ff14d64f-0fcb-45af-8313-9ae3ff788052" tvg-name="Zee Bangla Sonar" tvg-logo="https://s3.aynaott.com/storage/1f25888b68626ed736acf35824905916" group-title="Indian Bangla",Zee Bangla Sonar
- tvg-name: Zee Bangla Sonar
- tvg-id: ff14d64f-0fcb-45af-8313-9ae3ff788052
- Logo: https://s3.aynaott.com/storage/1f25888b68626ed736acf35824905916
- Group: Indian Bangla
- Stream: https://d1g8wgjurz8via.cloudfront.net/bpk-tv/NGCHD/default/NGCHD.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Spice FM
- EXTINF: #EXTINF:-1 tvg-id="ce5789db-3110-4d90-a4fc-a8cc7c32a6a6" tvg-name="Spice FM" tvg-logo="https://s3.aynaott.com/storage/d51be74cd5c23e19cb7e8c81029c2af9" group-title="Radio",Spice FM
- tvg-name: Spice FM
- tvg-id: ce5789db-3110-4d90-a4fc-a8cc7c32a6a6
- Logo: https://s3.aynaott.com/storage/d51be74cd5c23e19cb7e8c81029c2af9
- Group: Radio
- Stream: https://stream.spicefmbd.com/stream.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.89s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Radio Bhumi 92.80 FM
- EXTINF: #EXTINF:-1 tvg-id="c8a198a5-cf2b-47db-9dea-819600c80e0c" tvg-name="Radio Bhumi 92.80 FM" tvg-logo="https://s3.aynaott.com/storage/13e3353730d4ec9243de82bf735ee2c5" group-title="Radio",Radio Bhumi 92.80 FM
- tvg-name: Radio Bhumi 92.80 FM
- tvg-id: c8a198a5-cf2b-47db-9dea-819600c80e0c
- Logo: https://s3.aynaott.com/storage/13e3353730d4ec9243de82bf735ee2c5
- Group: Radio
- Stream: https://apollo.ihostman.com/8002/stream
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: URLError, URLError, URLError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Peoples Radio
- EXTINF: #EXTINF:-1 tvg-id="c0eb976e-c0ef-42e5-abf5-af9e0e619ef4" tvg-name="Peoples Radio" tvg-logo="https://s3.aynaott.com/storage/08881e3043acc1d8671a055f1c8b2a91" group-title="Radio",Peoples Radio
- tvg-name: Peoples Radio
- tvg-id: c0eb976e-c0ef-42e5-abf5-af9e0e619ef4
- Logo: https://s3.aynaott.com/storage/08881e3043acc1d8671a055f1c8b2a91
- Group: Radio
- Stream: http://s3.myradiostream.com:14498/;stream.mp3
- Tier: STRONG (3/3 passed)
- Average latency: 0.886s
- Probe results: http_media_response_pass, http_media_response_pass, http_media_response_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Radio Bangladesh CO
- EXTINF: #EXTINF:-1 tvg-id="95d7aeeb-37ce-49fb-b819-930b1a9636db" tvg-name="Radio Bangladesh CO" tvg-logo="https://s3.aynaott.com/storage/af1ee0428972bbd41653a75ebe891f92" group-title="Radio",Radio Bangladesh CO
- tvg-name: Radio Bangladesh CO
- tvg-id: 95d7aeeb-37ce-49fb-b819-930b1a9636db
- Logo: https://s3.aynaott.com/storage/af1ee0428972bbd41653a75ebe891f92
- Group: Radio
- Stream: http://radiobangladesh.co.uk:8000/live
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: URLError, URLError, URLError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Relaks Radio
- EXTINF: #EXTINF:-1 tvg-id="08264a87-e3f4-4310-bf6c-f9d450595884" tvg-name="Relaks Radio" tvg-logo="https://s3.aynaott.com/storage/2127a03bd8ebe021b6bff9bdcdfb1973" group-title="Radio",Relaks Radio
- tvg-name: Relaks Radio
- tvg-id: 08264a87-e3f4-4310-bf6c-f9d450595884
- Logo: https://s3.aynaott.com/storage/2127a03bd8ebe021b6bff9bdcdfb1973
- Group: Radio
- Stream: http://stream.spicefmbd.com/stream.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.605s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Bangla Radio
- EXTINF: #EXTINF:-1 tvg-id="89c6366b-4a2a-46ad-ad8b-feb324a64ea3" tvg-name="Bangla Radio" tvg-logo="https://s3.aynaott.com/storage/155b665c91fc74cf01b2b43d4b8c3e09" group-title="Radio",Bangla Radio
- tvg-name: Bangla Radio
- tvg-id: 89c6366b-4a2a-46ad-ad8b-feb324a64ea3
- Logo: https://s3.aynaott.com/storage/155b665c91fc74cf01b2b43d4b8c3e09
- Group: Radio
- Stream: https://apollo.ihostman.com:8002/stream?icy=https
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: URLError, URLError, URLError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Saudia Radio
- EXTINF: #EXTINF:-1 tvg-id="47c1f346-8f50-467d-b4ba-8c6084950aa9" tvg-name="Saudia Radio" tvg-logo="https://s3.aynaott.com/storage/76d7d7446ee57ec14ff67c1678725d19" group-title="Radio",Saudia Radio
- tvg-name: Saudia Radio
- tvg-id: 47c1f346-8f50-467d-b4ba-8c6084950aa9
- Logo: https://s3.aynaott.com/storage/76d7d7446ee57ec14ff67c1678725d19
- Group: Radio
- Stream: https://live.kwikmotion.com/sbrksasaudiaradiolive/srpksasaudiaradio/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.247s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Unite8 Sports 1
- EXTINF: #EXTINF:-1 tvg-id="f27de012-0785-4152-892a-014a497e234e" tvg-name="Unite8 Sports 1" tvg-logo="https://s3.aynaott.com/storage/4380e37cf05dc85035434fe0e395974d" group-title="Latest",Unite8 Sports 1
- tvg-name: Unite8 Sports 1
- tvg-id: f27de012-0785-4152-892a-014a497e234e
- Logo: https://s3.aynaott.com/storage/4380e37cf05dc85035434fe0e395974d
- Group: Latest
- Stream: https://tvsen6.aynaott.com/superlaliga/index.m3u8?e=1784102646&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=ca6007374eda23b74a8328c74fb0adf0
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Unite8 Sports 2
- EXTINF: #EXTINF:-1 tvg-id="e9943a0d-a64f-4da6-9a12-023d604dc6b1" tvg-name="Unite8 Sports 2" tvg-logo="https://s3.aynaott.com/storage/bec77d9ab072a37a8912d9d4f9853298" group-title="Latest",Unite8 Sports 2
- tvg-name: Unite8 Sports 2
- tvg-id: e9943a0d-a64f-4da6-9a12-023d604dc6b1
- Logo: https://s3.aynaott.com/storage/bec77d9ab072a37a8912d9d4f9853298
- Group: Latest
- Stream: https://tvsen7.aynaott.com/Sports1/index.m3u8?e=1784102646&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&ip=52.157.32.49&token=6e80b0021171278f37f9970c64f7e10f
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Green TV HD
- EXTINF: #EXTINF:-1 tvg-id="ae87cbb4-8054-41e5-99ee-df09d9e0ac5e" tvg-name="Green TV HD" tvg-logo="https://s3.aynaott.com/storage/499219599639007120dc540bdc6e7d9d" group-title="Latest",Green TV HD
- tvg-name: Green TV HD
- tvg-id: ae87cbb4-8054-41e5-99ee-df09d9e0ac5e
- Logo: https://s3.aynaott.com/storage/499219599639007120dc540bdc6e7d9d
- Group: Latest
- Stream: https://tvsen6.aynaott.com/cLuA3hJR/index.m3u8?e=1784102650&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=4611739ee78a2cc302c5eb6c7e0ec1d9
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## PTV Sports
- EXTINF: #EXTINF:-1 tvg-id="eacf6c3f-0773-4bc3-a03a-cfee09f10348" tvg-name="PTV Sports" tvg-logo="https://s3.aynaott.com/storage/9d9d7cbfba5a8ceea648bbd963ad1014" group-title="Football",PTV Sports
- tvg-name: PTV Sports
- tvg-id: eacf6c3f-0773-4bc3-a03a-cfee09f10348
- Logo: https://s3.aynaott.com/storage/9d9d7cbfba5a8ceea648bbd963ad1014
- Group: Football
- Stream: https://tvsen7.aynaott.com/zY3hJ7pQ2vM5gD8s/index.m3u8?e=1784102651&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&ip=52.157.32.49&token=258517a6abcacd20116947f2c3132059
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Espn
- EXTINF: #EXTINF:-1 tvg-id="e263cd7f-45e9-4bc6-a350-bf968eb51b14" tvg-name="Espn" tvg-logo="https://s3.aynaott.com/storage/b46df1959322aa48d270a6b163234c76" group-title="Football",Espn
- tvg-name: Espn
- tvg-id: e263cd7f-45e9-4bc6-a350-bf968eb51b14
- Logo: https://s3.aynaott.com/storage/b46df1959322aa48d270a6b163234c76
- Group: Football
- Stream: https://tvsen5.aynaott.com/espn/index.m3u8?e=1784102653&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=fbc560646ea38d9fce118fcd264926c5
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## A sports
- EXTINF: #EXTINF:-1 tvg-id="a3d48c46-7902-45e2-abf9-0fab60c4d117" tvg-name="A sports" tvg-logo="https://s3.aynaott.com/storage/64de30d2df9b2a888cb73f17614a9a8b" group-title="Cricket",A sports
- tvg-name: A sports
- tvg-id: a3d48c46-7902-45e2-abf9-0fab60c4d117
- Logo: https://s3.aynaott.com/storage/64de30d2df9b2a888cb73f17614a9a8b
- Group: Cricket
- Stream: https://tvsen6.aynaott.com/zv68oqPDu7MZZwmHhRxt/index.m3u8?e=1784102655&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=833b5dd42540ad3eaf690e4b371d5fec
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Cricket Gold
- EXTINF: #EXTINF:-1 tvg-id="7747ecdd-ba30-4737-a600-54fdcdbcfebd" tvg-name="Cricket Gold" tvg-logo="https://s3.aynaott.com/storage/7d20b575edc4e4b5276faa8c246e72a4" group-title="Cricket",Cricket Gold
- tvg-name: Cricket Gold
- tvg-id: 7747ecdd-ba30-4737-a600-54fdcdbcfebd
- Logo: https://s3.aynaott.com/storage/7d20b575edc4e4b5276faa8c246e72a4
- Group: Cricket
- Stream: https://tvsen6.aynaott.com/M2W2UR49dmeKbZnmdRzN/index.m3u8?e=1784102657&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=46102f1b8150e3d7fda5eb1ee9ffd94e
- Tier: STRONG (3/3 passed)
- Average latency: 0.818s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## BT Sports 2
- EXTINF: #EXTINF:-1 tvg-id="10bb1341-2aa8-4be2-8a25-76a75f5a3ee7" tvg-name="BT Sports 2" tvg-logo="https://s3.aynaott.com/storage/0b6e5ad3267e5a5897abbe8f3be7b78a" group-title="Cricket",BT Sports 2
- tvg-name: BT Sports 2
- tvg-id: 10bb1341-2aa8-4be2-8a25-76a75f5a3ee7
- Logo: https://s3.aynaott.com/storage/0b6e5ad3267e5a5897abbe8f3be7b78a
- Group: Cricket
- Stream: https://tvsen6.aynaott.com/btSport2/index.m3u8?e=1784102657&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=adb8565e4802294a0887f78480964696
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: TimeoutError, TimeoutError, TimeoutError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Willow TV
- EXTINF: #EXTINF:-1 tvg-id="abfabaee-3898-4279-8645-3da5b0232867" tvg-name="Willow TV" tvg-logo="https://s3.aynaott.com/storage/94a778ec3219f7eb54bdf1ee07a95788" group-title="Cricket",Willow TV
- tvg-name: Willow TV
- tvg-id: abfabaee-3898-4279-8645-3da5b0232867
- Logo: https://s3.aynaott.com/storage/94a778ec3219f7eb54bdf1ee07a95788
- Group: Cricket
- Stream: https://tvsen5.aynaott.com/willowhd/index.m3u8?e=1784102658&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&token=a9cdf8d7d3bacb7c8aea83611a6c3906
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## PTV Sports
- EXTINF: #EXTINF:-1 tvg-id="eacf6c3f-0773-4bc3-a03a-cfee09f10348" tvg-name="PTV Sports" tvg-logo="https://s3.aynaott.com/storage/9d9d7cbfba5a8ceea648bbd963ad1014" group-title="Cricket",PTV Sports
- tvg-name: PTV Sports
- tvg-id: eacf6c3f-0773-4bc3-a03a-cfee09f10348
- Logo: https://s3.aynaott.com/storage/9d9d7cbfba5a8ceea648bbd963ad1014
- Group: Cricket
- Stream: https://tvsen7.aynaott.com/zY3hJ7pQ2vM5gD8s/index.m3u8?e=1784102658&u=ee5437a7-c16b-4700-b317-a41b77d5cba9&ip=52.157.32.49&token=b75669e4aa0dd58c602b637ab66af304
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Deshi TV (720p)
- EXTINF: #EXTINF:-1 tvg-name="Deshi TV (720p)" group-title="Unknown",Deshi TV (720p)
- tvg-name: Deshi TV (720p)
- tvg-id: not set
- Logo: not set
- Group: Unknown
- Stream: https://deshitv.deshitv24.net/live/myStream/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.2s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Boishakhi TV
- EXTINF: #EXTINF:-1 tvg-name="Boishakhi TV" group-title="Unknown",Boishakhi TV
- tvg-name: Boishakhi TV
- tvg-id: not set
- Logo: not set
- Group: Unknown
- Stream: https://boishakhi.sonarbanglatv.com/boishakhi/boishakhitv/index.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Rajdhani TV (1080p)
- EXTINF: #EXTINF:-1 tvg-name="Rajdhani TV (1080p)" group-title="Unknown",Rajdhani TV (1080p)
- tvg-name: Rajdhani TV (1080p)
- tvg-id: not set
- Logo: not set
- Group: Unknown
- Stream: https://stream.shariarsuvo.com/hls6/rajdhaniweb.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.74s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Rajdhani TV (1080p)
- EXTINF: #EXTINF:-1 tvg-name="Rajdhani TV (1080p)" group-title="Unknown",Rajdhani TV (1080p)
- tvg-name: Rajdhani TV (1080p)
- tvg-id: not set
- Logo: not set
- Group: Unknown
- Stream: https://stream.shariarsuvo.com/hls5/rajdhanicable.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.801s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Ekushey TV (480p)
- EXTINF: #EXTINF:-1 tvg-name="Ekushey TV (480p)" group-title="Unknown",Ekushey TV (480p)
- tvg-name: Ekushey TV (480p)
- tvg-id: not set
- Logo: not set
- Group: Unknown
- Stream: https://ekusheyserver.com/etvlivesn.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.814s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Bein Sports Extra 2
- EXTINF: #EXTINF:-1 tvg-name="Bein Sports Extra 2" group-title="Sports",Bein Sports Extra 2
- tvg-name: Bein Sports Extra 2
- tvg-id: not set
- Logo: not set
- Group: Sports
- Stream: https://bein-esp-xumo.amagi.tv/playlistR1080p.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.064s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Pardesi TV
- EXTINF: #EXTINF:-1 tvg-name="Pardesi TV" group-title="India",Pardesi TV
- tvg-name: Pardesi TV
- tvg-id: not set
- Logo: not set
- Group: India
- Stream: http://stream.pardesitv.online/pardesi/tracks-v1a1/mono.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.166s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: India / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## MTRSPT
- EXTINF: #EXTINF:-1 tvg-name="MTRSPT" group-title="Sports",MTRSPT
- tvg-name: MTRSPT
- tvg-id: not set
- Logo: not set
- Group: Sports
- Stream: https://amg02873-kravemedia-mtrspt1-sportstribal-ajosc.amagi.tv/playlist/amg02873-kravemedia-mtrspt1-sportstribal/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.223s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Horse & Country
- EXTINF: #EXTINF:-1 tvg-name="Horse & Country" group-title="Sports",Horse & Country
- tvg-name: Horse & Country
- tvg-id: not set
- Logo: not set
- Group: Sports
- Stream: https://hncfree-samsungau.amagi.tv/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.147s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Hindi Hits HD
- EXTINF: #EXTINF:-1 tvg-name="Hindi Hits HD" group-title="Music",Hindi Hits HD
- tvg-name: Hindi Hits HD
- tvg-id: not set
- Logo: not set
- Group: Music
- Stream: http://146.59.253.52:8080/hindihitshd/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.173s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sony TV HD
- EXTINF: #EXTINF:-1 tvg-name="Sony TV HD" group-title="India",Sony TV HD
- tvg-name: Sony TV HD
- tvg-id: not set
- Logo: not set
- Group: India
- Stream: http://premimum.online:80/live/jen12345/jen54321/98854.ts
- Tier: STRONG (3/3 passed)
- Average latency: 0.109s
- Probe results: http_media_response_pass, http_media_response_pass, http_media_response_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: India / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## DW
- EXTINF: #EXTINF:-1 tvg-name="DW" group-title="Others",DW
- tvg-name: DW
- tvg-id: not set
- Logo: not set
- Group: Others
- Stream: https://dwamdstream102.akamaized.net/hls/live/2015525/dwstream102/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.061s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Music TV
- EXTINF: #EXTINF:-1 tvg-name="Music TV" group-title="Music",Music TV
- tvg-name: Music TV
- tvg-id: not set
- Logo: not set
- Group: Music
- Stream: http://bitcdn-kronehit.bitmovin.com/v2/hls/chunklist_b3128000.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.451s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Trace Sport
- EXTINF: #EXTINF:-1 tvg-name="Trace Sport" group-title="Sports",Trace Sport
- tvg-name: Trace Sport
- tvg-id: not set
- Logo: not set
- Group: Sports
- Stream: https://lightning-tracesport-samsungau.amagi.tv/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.207s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Bhojpuri Cinema
- EXTINF: #EXTINF:-1 tvg-name="Bhojpuri Cinema" group-title="India",Bhojpuri Cinema
- tvg-name: Bhojpuri Cinema
- tvg-id: not set
- Logo: not set
- Group: India
- Stream: https://live-bhojpuri.akamaized.net/liveabr/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.22s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: India / HIGH / explicit_country_in_group_title
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Radio BBC
- EXTINF: #EXTINF:-1 tvg-name="Radio BBC" group-title="Radio",Radio BBC
- tvg-name: Radio BBC
- tvg-id: not set
- Logo: not set
- Group: Radio
- Stream: https://a.files.bbci.co.uk/ms6/live/3441A116-B12E-4D2F-ACA8-C1984642FA4B/audio/simulcast/hls/nonuk/audio_syndication_vlow_sbr_v1/cfs/bbc_world_service_news_internet.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.208s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Cricket Gold
- EXTINF: #EXTINF:-1 tvg-name="Cricket Gold" group-title="Sports",Cricket Gold
- tvg-name: Cricket Gold
- tvg-id: not set
- Logo: not set
- Group: Sports
- Stream: https://tvsen6.aynaott.com/M2W2UR49dmeKbZnmdRzN/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.539s
- Probe results: http_404, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## 30A Music
- EXTINF: #EXTINF:-1 tvg-name="30A Music" group-title="Music",30A Music
- tvg-name: 30A Music
- tvg-id: not set
- Logo: not set
- Group: Music
- Stream: https://30a-tv.com/music.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.629s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Rongeen TV
- EXTINF: #EXTINF:-1 tvg-name="Rongeen TV" group-title="Kids",Rongeen TV
- tvg-name: Rongeen TV
- tvg-id: not set
- Logo: not set
- Group: Kids
- Stream: https://server.thelegitpro.in/rongeentv/rongeentv/tracks-v1a1/mono.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.602s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TNT Music
- EXTINF: #EXTINF:-1 tvg-name="TNT Music" group-title="Music",TNT Music
- tvg-name: TNT Music
- tvg-id: not set
- Logo: not set
- Group: Music
- Stream: https://tntm.mediacdn.ru/cdn/tntmusic/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.867s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: abusaeeidx/Mrgify-BDIX-IPTV / UNKNOWN
- Playlist: https://github.com/abusaeeidx/Mrgify-BDIX-IPTV/blob/main/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## T Sports (1080p)
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports (1080p)
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: https://tvsen5.aynaott.com/TnMn5kZz8aLm/index.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / country_named_source_file
- Repository/license: tunnabri-ops/BDIX-IPTV / MIT
- Playlist: https://github.com/tunnabri-ops/BDIX-IPTV/blob/main/bdix/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## T Sports
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: https://tvsen5.aynaott.com/TnMn5kZz8aLm/tracks-v1a1/mono.ts.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / country_named_source_file
- Repository/license: tunnabri-ops/BDIX-IPTV / MIT
- Playlist: https://github.com/tunnabri-ops/BDIX-IPTV/blob/main/bdix/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## T Sports HD
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: http://103.135.253.32:8080/T-SPORTS-FULL-HD/tracks-v1a1/mono.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: URLError, URLError, URLError
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / country_named_source_file
- Repository/license: tunnabri-ops/BDIX-IPTV / MIT
- Playlist: https://github.com/tunnabri-ops/BDIX-IPTV/blob/main/bdix/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## T Sports HD
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: http://rgkkw.live:80/live/1Aoen7elp5/IgMJ60tmAa/130714.ts
- Tier: STRONG (3/3 passed)
- Average latency: 1.001s
- Probe results: http_media_response_pass, http_media_response_pass, http_media_response_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / country_named_source_file
- Repository/license: tunnabri-ops/BDIX-IPTV / MIT
- Playlist: https://github.com/tunnabri-ops/BDIX-IPTV/blob/main/bdix/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## T Sports 7
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports 7
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: https://live-us1.thaimomo.com/live-as/chtsport-1/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.058s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / country_named_source_file
- Repository/license: tunnabri-ops/BDIX-IPTV / MIT
- Playlist: https://github.com/tunnabri-ops/BDIX-IPTV/blob/main/bdix/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## T Sports HD
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: https://s1.itcnbd.live/T-Sports-HD/tracks-v1a1/mono.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / country_named_source_file
- Repository/license: tunnabri-ops/BDIX-IPTV / MIT
- Playlist: https://github.com/tunnabri-ops/BDIX-IPTV/blob/main/bdix/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## T Sports HD
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: https://tvsen5.aynaott.com/TnMn5kZz8aLmjklkk/index.m3u8#skym3u.dev
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / country_named_source_file
- Repository/license: tunnabri-ops/BDIX-IPTV / MIT
- Playlist: https://github.com/tunnabri-ops/BDIX-IPTV/blob/main/bdix/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## T Sports HD
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: http://rgkkw.live/live/1Aoen7elp5/IgMJ60tmAa/130714.ts
- Tier: STRONG (3/3 passed)
- Average latency: 0.952s
- Probe results: http_media_response_pass, http_media_response_pass, http_media_response_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / country_named_source_file
- Repository/license: tunnabri-ops/BDIX-IPTV / MIT
- Playlist: https://github.com/tunnabri-ops/BDIX-IPTV/blob/main/bdix/playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## T Sports (720p)
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports (720p)
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: https://rangdhonulive.samiulislamabhi.workers.dev/TSportsSD/tracks-v1a1/mono.ts.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_451, http_451, http_451
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / country_named_source_file
- Repository/license: tunnabri-ops/BDIX-IPTV / MIT
- Playlist: https://github.com/tunnabri-ops/BDIX-IPTV/blob/main/bdix/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## T Sports HD
- EXTINF: #EXTINF:-1 group-title="Sports" tvg-logo="https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg",T Sports HD
- tvg-name: not set
- tvg-id: not set
- Logo: https://raw.githubusercontent.com/abusaeeidx/T-Sports-Playlist-Auto-Update/refs/heads/main/images/images%20(6)%20(9).jpeg
- Group: Sports
- Stream: https://ay-obiram.emonsa4.workers.dev/t-sports-hd.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / country_named_source_file
- Repository/license: tunnabri-ops/BDIX-IPTV / MIT
- Playlist: https://github.com/tunnabri-ops/BDIX-IPTV/blob/main/bdix/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## TNT Sport 1
- EXTINF: #EXTINF:-1 tvg-id="a57241fe-02b1-4a39-a602-84a57622be6c" tvg-name="TNT Sport 1" tvg-logo="https://s3.aynaott.com/storage/a3d1a4112bc7c6ee337871b58449542c" group-title="Sports",TNT Sport 1
- tvg-name: TNT Sport 1
- tvg-id: a57241fe-02b1-4a39-a602-84a57622be6c
- Logo: https://s3.aynaott.com/storage/a3d1a4112bc7c6ee337871b58449542c
- Group: Sports
- Stream: http://103.205.133.70/TntSports1HD/index.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / MEDIUM / country_named_source_file
- Repository/license: tunnabri-ops/BDIX-IPTV / MIT
- Playlist: https://github.com/tunnabri-ops/BDIX-IPTV/blob/main/bdix/playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## NTV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",NTV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/n_tv/playlist.m3u8?edge-cache-token=Expires=1798304393~Starts=1798300793~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=qf2GF_zOTcItnOPZd8BZvXUz__ex_lo7RByMvt8mN2XFdxHhjrmPhZkKZMBhxrKO9LgRV7daYAJ_IWtgDK1dAw&nocache=1798300782246
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Channel i
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Channel i
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/channel_i/playlist.m3u8?edge-cache-token=Expires=1798304394~Starts=1798300794~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=t3RppU01cU5a8z2XjgmUWbbf16kFvPJHzn4FkU3z_xTfaNcHgOYyWpjz28rWPKvCjjHWHCxHOq2GB2FLr5qJCg&nocache=1798300783567
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Somoy TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Somoy TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/somoy_tv/playlist.m3u8?edge-cache-token=Expires=1798304395~Starts=1798300795~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=_5GRXq6TemIPpDzGBk5GG5ySqU0hyzt-rwUCE-DGAel5O4Q5WDDVsd1PtyhjJoPEGpBw6JLjiDib12dPU5VCBg&nocache=1798300784487
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Bangla TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Bangla TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/bangla_tv/playlist.m3u8?edge-cache-token=Expires=1798304396~Starts=1798300796~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=i3xOH3kV0-_F0DyZ--kmtYi_ZoOgO3xuLqHtTLi9YvC03OXzFuaZyBIcqbiJpUARmm5cxTOol3jcOWrjuKS7Cg&nocache=1798300785407
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Global TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Global TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/globaltv/playlist.m3u8?edge-cache-token=Expires=1798304397~Starts=1798300797~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=Bc2xhkTmGLpvp2LgQfhqpMkyTE_bfnWCuZF9pyPSpbZgW6Pbf3opGVuyj1McETWmqxmAHzXYq5457U_OuBCJAQ&nocache=1798300786351
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Toffee Movies
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Toffee Movies
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/toffee_movie/playlist.m3u8?edge-cache-token=Expires=1798304398~Starts=1798300798~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=uuWPTPnR2gQR7C39-ClnBDUyKASg5bJcJOt0pTLaYqrquuaN3HfC92lNQ_f-MJ8Lpem-vZ4ibMLYWqvA5IVaCQ&nocache=1798300787305
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Jamuna TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Jamuna TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/jamuna_tv/playlist.m3u8?edge-cache-token=Expires=1798304399~Starts=1798300799~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=zr9oOrYiPyp9muC2lQyQWE8Pe8XMSJ69Rkir5OyaEwC8SAr7UOl9B5BUijdQFuuVK9xBPD72FMSat7TZx7dcBA&nocache=1798300788263
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Rajdhani TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Rajdhani TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/rajdhani_tv/playlist.m3u8?edge-cache-token=Expires=1798304400~Starts=1798300800~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=50Ta5F1xHDlG4Sofa53T4B2AGN3V1EixuloaoPAEea1ON3sLJUv_5okpwnqCTYC6p0CDRVKPkDZWxkl0vYqjBg&nocache=1798300789184
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Independent TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Independent TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/independent_tv/playlist.m3u8?edge-cache-token=Expires=1798304401~Starts=1798300801~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=-BsLPbYFOZWU7_W3DK-OVMyGyLRzPfLjvxWKgn0ZrcfNmFR93XcmQsxf1gEfg249CblTgWV63ctPD3qTk4KzCQ&nocache=1798300790120
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Toffee TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Toffee TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/toffee_drama/playlist.m3u8?edge-cache-token=Expires=1798304402~Starts=1798300802~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=qFbwYfEUC0l1lh3VXOUIcL1V_kRINoIfWuYY1hRkTfR6GW_Lao8zbsIX0_0me-rBjLQefz7h2DsS5C8F-aGkCQ&nocache=1798300791033
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Channel S
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Channel S
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/channel_s_tv/playlist.m3u8?edge-cache-token=Expires=1798304402~Starts=1798300802~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=qFbwYfEUC0l1lh3VXOUIcL1V_kRINoIfWuYY1hRkTfR6GW_Lao8zbsIX0_0me-rBjLQefz7h2DsS5C8F-aGkCQ&nocache=1798300791968
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Ekattor TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Ekattor TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/ekattor_tv/playlist.m3u8?edge-cache-token=Expires=1798304403~Starts=1798300803~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=RltXIVdly_3IxSjyLgMI9Bnud1mGw7eICBNstDysjsiWXplXsjfG1TSxJ2O-FMCAA84rdClKY6R2P-oLIy6PCg&nocache=1798300792935
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Ananda TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Ananda TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/anandatv/playlist.m3u8?edge-cache-token=Expires=1798304404~Starts=1798300804~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=fJ6DxwUQTgijJZhItTAq4pm883ByBavN47K53FpRnDx4sz7vUGKl28v6xFSxml5Aitlmaoj7FppOQGpOoPd8Dg&nocache=1798300793829
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Bijoy TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Bijoy TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/bijoytv/playlist.m3u8?edge-cache-token=Expires=1798304405~Starts=1798300805~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=ZQch8Jm8par4c6mb0KhwAmKkNLqT644V04KTa_EshLVzAV9poQo3D1t85unUswCMyGTbawe0PZHa-xPzBfDMCQ&nocache=1798300794822
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Islamic TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Islamic TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/islamic_tv/playlist.m3u8?edge-cache-token=Expires=1798304406~Starts=1798300806~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=W9ZAIhlT9J2M7h3_IbvdvjUg-l3pw9ZNCkb9hgOrFIXCLV2eqjU_2K6N0tBfj0FWr6vS4R31-H1H2DWfiWU-CQ&nocache=1798300795791
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Desh TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Desh TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/desh_tv/playlist.m3u8?edge-cache-token=Expires=1798304407~Starts=1798300807~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=Epb6F3K_IkEQeH2lT86xwCFYH9VS8bQn3TJ2SJusVaA_5hyzQ5Zw9_jXN6WhZMNQgZ_k8v9blqwV9jds740UAw&nocache=1798300796759
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Nexus TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Nexus TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/nexus_tv/playlist.m3u8?edge-cache-token=Expires=1798304408~Starts=1798300808~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=_I_4XtKpVmxC4X_ajwStFnDTEOhX1LtymjUNTurHKPHL9Ub1kvsd94QXUJ5LIhjFnWYLuMqbLvy6zzWtV1FoBA&nocache=1798300797651
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Mohona TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Mohona TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/mohona_tv/playlist.m3u8?edge-cache-token=Expires=1798304409~Starts=1798300809~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=dHlszzvWVGrml8unHdDNq6Z6VbioXZ9O9StjY-NHqQJHAzwlSc4Wwgd99D7IA3OJ5uSC9o3rFKF6kJbwhRzCAg&nocache=1798300798579
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Movie Bangla
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Movie Bangla
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/movie_bangla/playlist.m3u8?edge-cache-token=Expires=1798304410~Starts=1798300810~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=prBZoLuL4EU9pgW_WtoCivj4nQ4hJmHC38mAjcMHxEo0y5DrRmq2YdvHWyu5hVuOWH4eoqQy-hP8u3kIEErdDA&nocache=1798300799559
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Ekhon TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Ekhon TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/ekhon_tv/playlist.m3u8?edge-cache-token=Expires=1798304411~Starts=1798300811~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=DrNZhAA9wcVnYLszMiozxhzbGAeN44GlHttTrfhq8wrspuH2wpvPSnJj8ytVj6bVhD4BEln1hsj6SVzRKswJCQ&nocache=1798300800497
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Asian TV
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Asian TV
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/asian_tv/playlist.m3u8?edge-cache-token=Expires=1798304412~Starts=1798300812~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiNmUwMjVkZTQtZmQ5MS00NzlkLWIxMjgtYWYzMGMzMDllYjUxIn0~Signature=t35XbdP3COOQbw1ybAOn6cuU6jO_rDMJWKsjjCnPWCb4x_8QeWGSVOb5nCb2x4jFjncQQXXkeskw2PED1WXgCw&nocache=1798300801492
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Sonyyay
- EXTINF: #EXTINF:-1 group-title="Bangladesh",Sonyyay
- tvg-name: not set
- tvg-id: not set
- Logo: not set
- Group: Bangladesh
- Stream: https://prod-linear-media.toffeelive.com/cdn/live/sonyyay/playlist.m3u8?edge-cache-token=Expires=1797302002~Starts=1797298402~URLPrefix=aHR0cHM6Ly9wcm9kLWxpbmVhci1tZWRpYS50b2ZmZWVsaXZlLmNvbQ~Data=eyJzdWJzY3JpYmVyX2lkIjoiZDQ1MTYxMTMtZDE0Mi00NzQ0LTkxNGYtMmUxYmE2OWI2YzVkIn0~Signature=b_naaKEFUXXGtQp2vgbJnr3tH0E4_1tXPAVym-oTZiJy_q2BBk9vD64EASzUWeQYPTAzUIYa4vd_PodYOFu1Aw&nocache=1797298401101
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: dns_resolution_failed:gaierror, dns_resolution_failed:gaierror, dns_resolution_failed:gaierror
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Bangladesh / HIGH / explicit_country_in_group_title
- Repository/license: bdlivetv24/Bangladesh-BDIX-IPTV-M3U / UNKNOWN
- Playlist: https://github.com/bdlivetv24/Bangladesh-BDIX-IPTV-M3U/blob/main/live_tv.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Ekushey TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="EkusheyTV.bd@SD" tvg-name="Ekushey TV KBCT" tvg-logo="https://i.imgur.com/lRpkGHj.png" group-title="BD | News",Ekushey TV KBCT
- tvg-name: Ekushey TV KBCT
- tvg-id: EkusheyTV.bd@SD
- Logo: https://i.imgur.com/lRpkGHj.png
- Group: BD | News
- Stream: https://ekusheyserver.com/etvlivesn.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.758s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## RTV (Bangladesh) KBCT
- EXTINF: #EXTINF:-1 tvg-id="RTV.bd@SD" tvg-name="RTV (Bangladesh) KBCT" tvg-logo="https://i.imgur.com/yu8ugqt.png" group-title="BD | Entertainment",RTV (Bangladesh) KBCT
- tvg-name: RTV (Bangladesh) KBCT
- tvg-id: RTV.bd@SD
- Logo: https://i.imgur.com/yu8ugqt.png
- Group: BD | Entertainment
- Stream: https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/rtv-sg.stream/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.403s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Boishakhi TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="BoishakhiTV.bd@SD" tvg-name="Boishakhi TV KBCT" tvg-logo="https://i.imgur.com/gxL05Y4.png" group-title="BD | Entertainment",Boishakhi TV KBCT
- tvg-name: Boishakhi TV KBCT
- tvg-id: BoishakhiTV.bd@SD
- Logo: https://i.imgur.com/gxL05Y4.png
- Group: BD | Entertainment
- Stream: https://boishakhi.sonarbanglatv.com/boishakhi/boishakhitv/index.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## My TV (Bangladesh) KBCT
- EXTINF: #EXTINF:-1 tvg-id="MyTV.bd@SD" tvg-name="My TV (Bangladesh) KBCT" tvg-logo="https://i.imgur.com/475qK5T.png" group-title="BD | Entertainment",My TV (Bangladesh) KBCT
- tvg-name: My TV (Bangladesh) KBCT
- tvg-id: MyTV.bd@SD
- Logo: https://i.imgur.com/475qK5T.png
- Group: BD | Entertainment
- Stream: https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/mytv-up-off.stream/live-orgin/mytv-up-off.stream/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.212s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Movie Bangla KBCT
- EXTINF: #EXTINF:-1 tvg-id="MovieBangla.bd@SD" tvg-name="Movie Bangla KBCT" tvg-logo="https://www.jagobd.com/wp-content/uploads/2016/02/moviebangla.jpg?x50681" group-title="BD | Movies",Movie Bangla KBCT
- tvg-name: Movie Bangla KBCT
- tvg-id: MovieBangla.bd@SD
- Logo: https://www.jagobd.com/wp-content/uploads/2016/02/moviebangla.jpg?x50681
- Group: BD | Movies
- Stream: http://alvetv.com/moviebanglatv/8080/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.682s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Madani Channel Bangla KBCT
- EXTINF: #EXTINF:-1 tvg-id="MadaniChannelBangla.bd@SD" tvg-name="Madani Channel Bangla KBCT" tvg-logo="https://i.imgur.com/vIJTVia.png" group-title="BD | Religious",Madani Channel Bangla KBCT
- tvg-name: Madani Channel Bangla KBCT
- tvg-id: MadaniChannelBangla.bd@SD
- Logo: https://i.imgur.com/vIJTVia.png
- Group: BD | Religious
- Stream: https://streaming.madanichannel.tv/static/streaming-playlists/hls/d3e49b76-ac06-4689-a641-9200445b647f/master.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## M3U World 4K KBCT
- EXTINF: #EXTINF:-1 tvg-id="M3UWorld4K.bd@HD" tvg-name="M3U World 4K KBCT" tvg-logo="https://i.imgur.com/9V6lrgV.png" group-title="BD | Documentary",M3U World 4K KBCT
- tvg-name: M3U World 4K KBCT
- tvg-id: M3UWorld4K.bd@HD
- Logo: https://i.imgur.com/9V6lrgV.png
- Group: BD | Documentary
- Stream: https://m3uworld4k.paid4k.workers.dev/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.809s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Matribhumi TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="MatribhumiTV.bd@HD" tvg-name="Matribhumi TV KBCT" tvg-logo="https://www.jagobd.com/wp-content/uploads/2024/10/matribhumi.jpg" group-title="BD | General",Matribhumi TV KBCT
- tvg-name: Matribhumi TV KBCT
- tvg-id: MatribhumiTV.bd@HD
- Logo: https://www.jagobd.com/wp-content/uploads/2024/10/matribhumi.jpg
- Group: BD | General
- Stream: http://live.playmax.live/matribhumi/index.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Rajdhani TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="RajdhaniTV.bd@HD" tvg-name="Rajdhani TV KBCT" tvg-logo="https://i.imgur.com/MBm2gPz.jpeg" group-title="BD | General",Rajdhani TV KBCT
- tvg-name: Rajdhani TV KBCT
- tvg-id: RajdhaniTV.bd@HD
- Logo: https://i.imgur.com/MBm2gPz.jpeg
- Group: BD | General
- Stream: https://stream.shariarsuvo.com/hls5/rajdhanicable.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.74s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TV13 Gujarati KBCT
- EXTINF: #EXTINF:-1 tvg-id="TV13Gujarati.in@SD" tvg-name="TV13 Gujarati KBCT" tvg-logo="https://www.tv13gujarati.com/assets/front/img/footer-logo.jpg" group-title="IN | News",TV13 Gujarati KBCT
- tvg-name: TV13 Gujarati KBCT
- tvg-id: TV13Gujarati.in@SD
- Logo: https://www.tv13gujarati.com/assets/front/img/footer-logo.jpg
- Group: IN | News
- Stream: https://live.wrencdn.in/wrencdn/hls/tv13_web/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.626s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TV27 News KBCT
- EXTINF: #EXTINF:-1 tvg-id="TV27News.in@SD" tvg-name="TV27 News KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/TV27_News.png" group-title="IN | News",TV27 News KBCT
- tvg-name: TV27 News KBCT
- tvg-id: TV27News.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/TV27_News.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/tv27/index.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## TV30 India KBCT
- EXTINF: #EXTINF:-1 tvg-id="TV30India.in@SD" tvg-name="TV30 India KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/TV30India.png" group-title="IN | News",TV30 India KBCT
- tvg-name: TV30 India KBCT
- tvg-id: TV30India.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/TV30India.png
- Group: IN | News
- Stream: https://stream.tv30bharat.com/hls/shree/bhattji.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.831s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TV45 KBCT
- EXTINF: #EXTINF:-1 tvg-id="TV45.in@SD" tvg-name="TV45 KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/TV45.png" group-title="IN | News",TV45 KBCT
- tvg-name: TV45 KBCT
- tvg-id: TV45.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/TV45.png
- Group: IN | News
- Stream: https://server.livelegitpro.in/bnews24/bnews24/video.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.616s
- Probe results: hls_manifest_child_and_segment_pass, http_404, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TV5 News KBCT
- EXTINF: #EXTINF:-1 tvg-id="TV5News.in@SD" tvg-name="TV5 News KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TV5_TELUGU/images/LOGO_HD/image.png" group-title="IN | News",TV5 News KBCT
- tvg-name: TV5 News KBCT
- tvg-id: TV5News.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TV5_TELUGU/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/387/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.726s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TV7 Bharat KBCT
- EXTINF: #EXTINF:-1 tvg-id="TV7Bharat.in@SD" tvg-name="TV7 Bharat KBCT" tvg-logo="https://tv7bharat.tv/wp-content/uploads/2023/07/Logo-Bharat.jpg" group-title="IN | News",TV7 Bharat KBCT
- tvg-name: TV7 Bharat KBCT
- tvg-id: TV7Bharat.in@SD
- Logo: https://tv7bharat.tv/wp-content/uploads/2023/07/Logo-Bharat.jpg
- Group: IN | News
- Stream: https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/797fcff8-10d6-4c9c-a409-8d0c4fa5c8dd/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.323s
- Probe results: http_404, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TV7 National KBCT
- EXTINF: #EXTINF:-1 tvg-id="TV7National.in@SD" tvg-name="TV7 National KBCT" tvg-logo="https://d3jnkp3lrs2hd5.cloudfront.net/images/100x100/52ac91e7-2c9d-415b-a63f-fb41413105ff.jpg" group-title="IN | News",TV7 National KBCT
- tvg-name: TV7 National KBCT
- tvg-id: TV7National.in@SD
- Logo: https://d3jnkp3lrs2hd5.cloudfront.net/images/100x100/52ac91e7-2c9d-415b-a63f-fb41413105ff.jpg
- Group: IN | News
- Stream: https://stream.ottlive.co.in/tv7national/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.901s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TV9 Bangla KBCT
- EXTINF: #EXTINF:-1 tvg-id="TV9Bangla.in@SD" tvg-name="TV9 Bangla KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TV9_BANGLA/images/LOGO_HD/image.png" group-title="IN | News",TV9 Bangla KBCT
- tvg-name: TV9 Bangla KBCT
- tvg-id: TV9Bangla.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TV9_BANGLA/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://amg01106-amg01106c1-amgplt0747.playout.now3.amagi.tv/amg01106c1/hls.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.111s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TV9 Bharatvarsh KBCT
- EXTINF: #EXTINF:-1 tvg-id="TV9Bharatvarsh.in@SD" tvg-name="TV9 Bharatvarsh KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TV9_BHARATVARSH/images/LOGO_HD/image.png" group-title="IN | News",TV9 Bharatvarsh KBCT
- tvg-name: TV9 Bharatvarsh KBCT
- tvg-id: TV9Bharatvarsh.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TV9_BHARATVARSH/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://amg01106-amg01106c2-amgplt0747.playout.now3.amagi.tv/amg01106c2/hls.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.115s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TV9 Gujarati KBCT
- EXTINF: #EXTINF:-1 tvg-id="TV9Gujarati.in@SD" tvg-name="TV9 Gujarati KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TV9_GUJARATI/images/LOGO_HD/image.png" group-title="IN | News",TV9 Gujarati KBCT
- tvg-name: TV9 Gujarati KBCT
- tvg-id: TV9Gujarati.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TV9_GUJARATI/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://amg01106-amg01106c6-amgplt0747.playout.now3.amagi.tv/amg01106c6/hls.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.1s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TV9 Kannada KBCT
- EXTINF: #EXTINF:-1 tvg-id="TV9Kannada.in@SD" tvg-name="TV9 Kannada KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TV9_KANNADA/images/LOGO_HD/image.png" group-title="IN | News",TV9 Kannada KBCT
- tvg-name: TV9 Kannada KBCT
- tvg-id: TV9Kannada.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TV9_KANNADA/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://amg01106-amg01106c5-amgplt0747.playout.now3.amagi.tv/amg01106c5/hls.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.082s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TV9 Marathi KBCT
- EXTINF: #EXTINF:-1 tvg-id="TV9Marathi.in@SD" tvg-name="TV9 Marathi KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TV9_MARATHI/images/LOGO_HD/image.png" group-title="IN | News",TV9 Marathi KBCT
- tvg-name: TV9 Marathi KBCT
- tvg-id: TV9Marathi.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TV9_MARATHI/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://amg01106-amg01106c7-amgplt0747.playout.now3.amagi.tv/amg01106c7/hls.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.082s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TV9 Telugu KBCT
- EXTINF: #EXTINF:-1 tvg-id="TV9Telugu.in@SD" tvg-name="TV9 Telugu KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TV9_TELUGU_NEWS/images/LOGO_HD/image.png" group-title="IN | News",TV9 Telugu KBCT
- tvg-name: TV9 Telugu KBCT
- tvg-id: TV9Telugu.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TV9_TELUGU_NEWS/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://amg01106-amg01106c4-amgplt0747.playout.now3.amagi.tv/amg01106c4/hls.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.085s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TVN News KBCT
- EXTINF: #EXTINF:-1 tvg-id="TVNNews.in@SD" tvg-name="TVN News KBCT" tvg-logo="https://www.vivalivetv.com/public/files/shows/0/1/4037-800x450-FFFFFF.jpg" group-title="IN | News",TVN News KBCT
- tvg-name: TVN News KBCT
- tvg-id: TVNNews.in@SD
- Logo: https://www.vivalivetv.com/public/files/shows/0/1/4037-800x450-FFFFFF.jpg
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/10010/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.026s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Aaj Tak HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="AajTak.in@HD" tvg-name="Aaj Tak HD KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_AAJ_TAK/images/LOGO_HD/image.png" group-title="IN | News",Aaj Tak HD KBCT
- tvg-name: Aaj Tak HD KBCT
- tvg-id: AajTak.in@HD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_AAJ_TAK/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://feeds.intoday.in/aajtak/api/aajtakhd/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.205s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ABP Ananda KBCT
- EXTINF: #EXTINF:-1 tvg-id="ABPAnanda.in@SD" tvg-name="ABP Ananda KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s142518_ld_h15_aa.png?lock=720x540" group-title="IN | News",ABP Ananda KBCT
- tvg-name: ABP Ananda KBCT
- tvg-id: ABPAnanda.in@SD
- Logo: https://dtil.tmsimg.com/assets/s142518_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://d2l4ar6y3mrs4k.cloudfront.net/live-streaming/ananda-livetv/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.246s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ABP Asmita KBCT
- EXTINF: #EXTINF:-1 tvg-id="ABPAsmita.in@SD" tvg-name="ABP Asmita KBCT" tvg-logo="https://upload.wikimedia.org/wikipedia/commons/thumb/2/20/ABP_Asmita_logo.svg/500px-ABP_Asmita_logo.svg.png" group-title="IN | News",ABP Asmita KBCT
- tvg-name: ABP Asmita KBCT
- tvg-id: ABPAsmita.in@SD
- Logo: https://upload.wikimedia.org/wikipedia/commons/thumb/2/20/ABP_Asmita_logo.svg/500px-ABP_Asmita_logo.svg.png
- Group: IN | News
- Stream: https://d2l4ar6y3mrs4k.cloudfront.net/live-streaming/asmita-livetv/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.424s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ABP Ganga KBCT
- EXTINF: #EXTINF:-1 tvg-id="ABPGanga.in@SD" tvg-name="ABP Ganga KBCT" tvg-logo="https://upload.wikimedia.org/wikipedia/commons/thumb/c/cf/ABP_Ganga.svg/500px-ABP_Ganga.svg.png" group-title="IN | News",ABP Ganga KBCT
- tvg-name: ABP Ganga KBCT
- tvg-id: ABPGanga.in@SD
- Logo: https://upload.wikimedia.org/wikipedia/commons/thumb/c/cf/ABP_Ganga.svg/500px-ABP_Ganga.svg.png
- Group: IN | News
- Stream: https://d2l4ar6y3mrs4k.cloudfront.net/live-streaming/ganga-livetv/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.297s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ABP Majha KBCT
- EXTINF: #EXTINF:-1 tvg-id="ABPMajha.in@SD" tvg-name="ABP Majha KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s142521_ld_h15_aa.png?lock=720x540" group-title="IN | News",ABP Majha KBCT
- tvg-name: ABP Majha KBCT
- tvg-id: ABPMajha.in@SD
- Logo: https://dtil.tmsimg.com/assets/s142521_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/471/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.911s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ABP News KBCT
- EXTINF: #EXTINF:-1 tvg-id="ABPNews.in@SD" tvg-name="ABP News KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s158138_ld_h15_aa.png?lock=720x540" group-title="IN | News",ABP News KBCT
- tvg-name: ABP News KBCT
- tvg-id: ABPNews.in@SD
- Logo: https://dtil.tmsimg.com/assets/s158138_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://abpmitv.akamaized.net/hls/live/2042842/abpnews/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.528s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ABP Sanjha KBCT
- EXTINF: #EXTINF:-1 tvg-id="ABPSanjha.in@SD" tvg-name="ABP Sanjha KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/ABP_Sanjha.png" group-title="IN | News",ABP Sanjha KBCT
- tvg-name: ABP Sanjha KBCT
- tvg-id: ABPSanjha.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/ABP_Sanjha.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/641/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.953s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NDTV KBCT
- EXTINF: #EXTINF:-1 tvg-id="NDTV.in@SD" tvg-name="NDTV KBCT" tvg-logo="https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c3/Ndtv-logo-new.svg/1280px-Ndtv-logo-new.svg.png" group-title="IN | News",NDTV KBCT
- tvg-name: NDTV KBCT
- tvg-id: NDTV.in@SD
- Logo: https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c3/Ndtv-logo-new.svg/1280px-Ndtv-logo-new.svg.png
- Group: IN | News
- Stream: https://web-ndtv24x7-uk.akamaized.net/hls/live/2109290/ndtv24x7uk/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.53s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NDTV 24x7 KBCT
- EXTINF: #EXTINF:-1 tvg-id="NDTV24x7.in@SD" tvg-name="NDTV 24x7 KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s154895_ld_h15_aa.png?lock=720x540" group-title="IN | News",NDTV 24x7 KBCT
- tvg-name: NDTV 24x7 KBCT
- tvg-id: NDTV24x7.in@SD
- Logo: https://dtil.tmsimg.com/assets/s154895_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/in/YuppTV/NDTV24x7.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.051s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NDTV India KBCT
- EXTINF: #EXTINF:-1 tvg-id="NDTVIndia.in@SD" tvg-name="NDTV India KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NDTV_INDIA/images/LOGO_HD/image.png" group-title="IN | News",NDTV India KBCT
- tvg-name: NDTV India KBCT
- tvg-id: NDTVIndia.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NDTV_INDIA/images/LOGO_HD/image.png
- Group: IN | News
- Stream: http://edge02.cdn.omxx.net/live/in/in/unit/ndtv_india/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.32s
- Probe results: hls_manifest_child_and_segment_pass, http_404, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NDTV Madhya Pradesh Chhattisgarh KBCT
- EXTINF: #EXTINF:-1 tvg-id="NDTVMadhyaPradeshChhattisgarh.in@SD" tvg-name="NDTV Madhya Pradesh Chhattisgarh KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NDTV_MPCG/images/LOGO_HD/image.png" group-title="IN | News",NDTV Madhya Pradesh Chhattisgarh KBCT
- tvg-name: NDTV Madhya Pradesh Chhattisgarh KBCT
- tvg-id: NDTVMadhyaPradeshChhattisgarh.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NDTV_MPCG/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://ndtvregional.akamaized.net/hls/live/2102726-b/ndtvmpcg/master_1.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.237s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NDTV Marathi KBCT
- EXTINF: #EXTINF:-1 tvg-id="NDTVMarathi.in@SD" tvg-name="NDTV Marathi KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NDTV_MARATHI/images/LOGO_HD/image.png" group-title="IN | News",NDTV Marathi KBCT
- tvg-name: NDTV Marathi KBCT
- tvg-id: NDTVMarathi.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NDTV_MARATHI/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://web-ndtv-marathi.akamaized.net/hls/live/2110470/ndtvmarathi/master_1.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.231s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NDTV Profit KBCT
- EXTINF: #EXTINF:-1 tvg-id="NDTVProfit.in@SD" tvg-name="NDTV Profit KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NDTV_PROFIT_PRIME/images/LOGO_HD/image.png" group-title="IN | News",NDTV Profit KBCT
- tvg-name: NDTV Profit KBCT
- tvg-id: NDTVProfit.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NDTV_PROFIT_PRIME/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://ndtvprofit.akamaized.net/hls/live/2107404/ndtvprofit/chunklist_5.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.158s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NDTV Rajasthan KBCT
- EXTINF: #EXTINF:-1 tvg-id="NDTVRajasthan.in@SD" tvg-name="NDTV Rajasthan KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NDTV_RAJASTHAN/images/LOGO_HD/image.png" group-title="IN | News",NDTV Rajasthan KBCT
- tvg-name: NDTV Rajasthan KBCT
- tvg-id: NDTVRajasthan.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NDTV_RAJASTHAN/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://ndtvregional.akamaized.net/hls/live/2102726-b/ndtvraj/master_1.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.217s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Republic Bangla KBCT
- EXTINF: #EXTINF:-1 tvg-id="RepublicBangla.in@SD" tvg-name="Republic Bangla KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_RSYMDOT_BANGLA/images/LOGO_HD/image.png" group-title="IN | News",Republic Bangla KBCT
- tvg-name: Republic Bangla KBCT
- tvg-id: RepublicBangla.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_RSYMDOT_BANGLA/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/270/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.808s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Republic Bharat KBCT
- EXTINF: #EXTINF:-1 tvg-id="RepublicBharat.in@SD" tvg-name="Republic Bharat KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143724_ld_h15_aa.png?lock=720x540" group-title="IN | News",Republic Bharat KBCT
- tvg-name: Republic Bharat KBCT
- tvg-id: RepublicBharat.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143724_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/1053/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.765s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Republic Kannada KBCT
- EXTINF: #EXTINF:-1 tvg-id="RepublicKannada.in@SD" tvg-name="Republic Kannada KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_RSYMDOTKANNADA/images/LOGO_HD/image.png" group-title="IN | News",Republic Kannada KBCT
- tvg-name: Republic Kannada KBCT
- tvg-id: RepublicKannada.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_RSYMDOTKANNADA/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://mumbai-edge.smartplaytv.in/republickannada/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.791s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Republic TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="RepublicTV.in@SD" tvg-name="Republic TV KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143723_ld_h15_aa.png?lock=720x540" group-title="IN | News",Republic TV KBCT
- tvg-name: Republic TV KBCT
- tvg-id: RepublicTV.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143723_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://samsung-republictv.amagi.tv/ts-ap-s1-n1/playlist/samsungin-republictv-samsungindia/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.419s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## India Today KBCT
- EXTINF: #EXTINF:-1 tvg-id="IndiaToday.in@SD" tvg-name="India Today KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_INDIA_TODAY/images/LOGO_HD/image.png" group-title="IN | News",India Today KBCT
- tvg-name: India Today KBCT
- tvg-id: IndiaToday.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_INDIA_TODAY/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://d2lk5u59tns74c.cloudfront.net/out/v1/d4435039c7d1433d9b9d0b6cdc9dd4ff/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.115s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 Assam North-East KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18AssamNorthEast.in@SD" tvg-name="News18 Assam North-East KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_ASSAM_NORTHSYMHYPEAST/images/LOGO_HD/image.png" group-title="IN | News",News18 Assam North-East KBCT
- tvg-name: News18 Assam North-East KBCT
- tvg-id: News18AssamNorthEast.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_ASSAM_NORTHSYMHYPEAST/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/News18_Assam_North_East_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.289s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 Bangla KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18Bangla.in@SD" tvg-name="News18 Bangla KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_BANGLA/images/LOGO_HD/image.png" group-title="IN | News",News18 Bangla KBCT
- tvg-name: News18 Bangla KBCT
- tvg-id: News18Bangla.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_BANGLA/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://amg01448-samsungin-news18bangla-samsungin-ad-qy.amagi.tv/playlist/amg01448-samsungin-news18bangla-samsungin/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.212s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 Bihar Jharkhand KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18BiharJharkhand.in@SD" tvg-name="News18 Bihar Jharkhand KBCT" tvg-logo="https://i.imgur.com/FQ3zDZE.png" group-title="IN | News",News18 Bihar Jharkhand KBCT
- tvg-name: News18 Bihar Jharkhand KBCT
- tvg-id: News18BiharJharkhand.in@SD
- Logo: https://i.imgur.com/FQ3zDZE.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/News18_Bihar_Jharkhand_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.11s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 Delhi NCR JK KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18DelhiNCRJK.in@SD" tvg-name="News18 Delhi NCR JK KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/News18JKLH.png" group-title="IN | News",News18 Delhi NCR JK KBCT
- tvg-name: News18 Delhi NCR JK KBCT
- tvg-id: News18DelhiNCRJK.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/News18JKLH.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/News18_JKLH_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.198s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 Gujarati KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18Gujarati.in@SD" tvg-name="News18 Gujarati KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_GUJARATI/images/LOGO_HD/image.png" group-title="IN | News",News18 Gujarati KBCT
- tvg-name: News18 Gujarati KBCT
- tvg-id: News18Gujarati.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_GUJARATI/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/News18_Gujarati_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.219s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 India KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18India.in@SD" tvg-name="News18 India KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_INDIA/images/LOGO_HD/image.png" group-title="IN | News",News18 India KBCT
- tvg-name: News18 India KBCT
- tvg-id: News18India.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_INDIA/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/News18_India_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.143s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 Kannada KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18Kannada.in@SD" tvg-name="News18 Kannada KBCT" tvg-logo="https://i.imgur.com/3XVFxdO.png" group-title="IN | News",News18 Kannada KBCT
- tvg-name: News18 Kannada KBCT
- tvg-id: News18Kannada.in@SD
- Logo: https://i.imgur.com/3XVFxdO.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/News18_Kannada_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.223s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 Kerala KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18Kerala.in@SD" tvg-name="News18 Kerala KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_KERALA/images/LOGO_HD/image.png" group-title="IN | News",News18 Kerala KBCT
- tvg-name: News18 Kerala KBCT
- tvg-id: News18Kerala.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_KERALA/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/News18_Kerala_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.136s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 Madhya Pradesh/Chhattisgarh KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18MadhyaPradeshChhattisgarh.in@SD" tvg-name="News18 Madhya Pradesh/Chhattisgarh KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_MADHYA_PRADESH_CHHATTISGARH/images/LOGO_HD/image.png" group-title="IN | News",News18 Madhya Pradesh/Chhattisgarh KBCT
- tvg-name: News18 Madhya Pradesh/Chhattisgarh KBCT
- tvg-id: News18MadhyaPradeshChhattisgarh.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_MADHYA_PRADESH_CHHATTISGARH/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/News18_MP_Chhattisgarh_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.125s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 Marathi KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18Marathi.in@SD" tvg-name="News18 Marathi KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_LOKMAT/images/LOGO_HD/image.png" group-title="IN | News",News18 Marathi KBCT
- tvg-name: News18 Marathi KBCT
- tvg-id: News18Marathi.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_LOKMAT/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/News18_Lokmat_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.358s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 Odia KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18Odia.in@SD" tvg-name="News18 Odia KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_ODIA/images/LOGO_HD/image.png" group-title="IN | News",News18 Odia KBCT
- tvg-name: News18 Odia KBCT
- tvg-id: News18Odia.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_ODIA/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/News18_Odia_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.12s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 Punjab/Haryana/Himachal KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18PunjabHaryanaHimachal.in@SD" tvg-name="News18 Punjab/Haryana/Himachal KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_PUNJAB_HARYANA/images/LOGO_HD/image.png" group-title="IN | News",News18 Punjab/Haryana/Himachal KBCT
- tvg-name: News18 Punjab/Haryana/Himachal KBCT
- tvg-id: News18PunjabHaryanaHimachal.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_PUNJAB_HARYANA/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/News18_Punjab_Haryana_HP_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.126s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 Rajasthan KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18Rajasthan.in@SD" tvg-name="News18 Rajasthan KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_RAJASTHAN/images/LOGO_HD/image.png" group-title="IN | News",News18 Rajasthan KBCT
- tvg-name: News18 Rajasthan KBCT
- tvg-id: News18Rajasthan.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_RAJASTHAN/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/News18_Rajasthan_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.39s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 Tamil Nadu KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18TamilNadu.in@SD" tvg-name="News18 Tamil Nadu KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_TAMIL_NADU/images/LOGO_HD/image.png" group-title="IN | News",News18 Tamil Nadu KBCT
- tvg-name: News18 Tamil Nadu KBCT
- tvg-id: News18TamilNadu.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_TAMIL_NADU/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/News18_Tamil_Nadu_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.155s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 Urdu KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18Urdu.in@SD" tvg-name="News18 Urdu KBCT" tvg-logo="https://i.imgur.com/8xnwMRR.png" group-title="IN | News",News18 Urdu KBCT
- tvg-name: News18 Urdu KBCT
- tvg-id: News18Urdu.in@SD
- Logo: https://i.imgur.com/8xnwMRR.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/News18_Urdu_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.121s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News18 Uttar Pradesh Uttarakhand KBCT
- EXTINF: #EXTINF:-1 tvg-id="News18UttarPradeshUttarakhand.in@SD" tvg-name="News18 Uttar Pradesh Uttarakhand KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_UTTAR_PRADESH_UTTARAKHAND/images/LOGO_HD/image.png" group-title="IN | News",News18 Uttar Pradesh Uttarakhand KBCT
- tvg-name: News18 Uttar Pradesh Uttarakhand KBCT
- tvg-id: News18UttarPradeshUttarakhand.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS18_UTTAR_PRADESH_UTTARAKHAND/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/News18_UP_Uttarakhand_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.402s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee News KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZeeNews.in@SD" tvg-name="Zee News KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG0023VWYC.png?lock=720x540" group-title="IN | News",Zee News KBCT
- tvg-name: Zee News KBCT
- tvg-id: ZeeNews.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG0023VWYC.png?lock=720x540
- Group: IN | News
- Stream: https://dknttpxmr0dwf.cloudfront.net/index_57.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.237s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## 10 TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="10TV.in@SD" tvg-name="10 TV KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_10TV/images/LOGO_HD/image.png" group-title="IN | News",10 TV KBCT
- tvg-name: 10 TV KBCT
- tvg-id: 10TV.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_10TV/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://mumbai-edge.smartplaytv.in/10TV/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.914s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## 4TV News KBCT
- EXTINF: #EXTINF:-1 tvg-id="4TVNews.in@SD" tvg-name="4TV News KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/4_TV.png" group-title="IN | News",4TV News KBCT
- tvg-name: 4TV News KBCT
- tvg-id: 4TVNews.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/4_TV.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/1007/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.675s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## 6 TV Telugu KBCT
- EXTINF: #EXTINF:-1 tvg-id="6TVTelugu.in@SD" tvg-name="6 TV Telugu KBCT" tvg-logo="https://i.imgur.com/l3EcRnZ.png" group-title="IN | News",6 TV Telugu KBCT
- tvg-name: 6 TV Telugu KBCT
- tvg-id: 6TVTelugu.in@SD
- Logo: https://i.imgur.com/l3EcRnZ.png
- Group: IN | News
- Stream: https://mumbai-edge.smartplaytv.in/6TVTelugu/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.786s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## 99TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="99TV.in@SD" tvg-name="99TV KBCT" tvg-logo="https://i.imgur.com/dZA4gel.png" group-title="IN | News",99TV KBCT
- tvg-name: 99TV KBCT
- tvg-id: 99TV.in@SD
- Logo: https://i.imgur.com/dZA4gel.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/1211/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.928s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Aaj Ki Khabar KBCT
- EXTINF: #EXTINF:-1 tvg-id="AajKiKhabar.in@SD" tvg-name="Aaj Ki Khabar KBCT" tvg-logo="https://m.media-amazon.com/images/I/71q8sOMPwHL.png" group-title="IN | News",Aaj Ki Khabar KBCT
- tvg-name: Aaj Ki Khabar KBCT
- tvg-id: AajKiKhabar.in@SD
- Logo: https://m.media-amazon.com/images/I/71q8sOMPwHL.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/aajkikhabar/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.649s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ABC News (India) KBCT
- EXTINF: #EXTINF:-1 tvg-id="ABCNews.in@SD" tvg-name="ABC News (India) KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/ABC_News.png" group-title="IN | News",ABC News (India) KBCT
- tvg-name: ABC News (India) KBCT
- tvg-id: ABCNews.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/ABC_News.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/abcnews/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.715s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ABN Andhra Jyoti KBCT
- EXTINF: #EXTINF:-1 tvg-id="ABNAndhraJyoti.in@SD" tvg-name="ABN Andhra Jyoti KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s142517_ld_h15_aa.png?lock=720x540" group-title="IN | News",ABN Andhra Jyoti KBCT
- tvg-name: ABN Andhra Jyoti KBCT
- tvg-id: ABNAndhraJyoti.in@SD
- Logo: https://dtil.tmsimg.com/assets/s142517_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://stream.ottlive.co.in/abnandhrajyothycdn/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.596s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## AJ Net News KBCT
- EXTINF: #EXTINF:-1 tvg-id="AJNetNews.in@SD" tvg-name="AJ Net News KBCT" tvg-logo="https://i.imgur.com/DT9VB1Q.png" group-title="IN | News",AJ Net News KBCT
- tvg-name: AJ Net News KBCT
- tvg-id: AJNetNews.in@SD
- Logo: https://i.imgur.com/DT9VB1Q.png
- Group: IN | News
- Stream: http://stream.logichost.in:1935/AJNET/live/chunklist_w1891201465.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.673s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## AKD Calcutta News KBCT
- EXTINF: #EXTINF:-1 tvg-id="AKDCalcuttaNews.in@SD" tvg-name="AKD Calcutta News KBCT" tvg-logo="https://ltsk-cdn.s3.eu-west-1.amazonaws.com/jumpstart/Temp_Live/cdn/HLS/Channel/transparentImages/Calcutta%20News.png" group-title="IN | News",AKD Calcutta News KBCT
- tvg-name: AKD Calcutta News KBCT
- tvg-id: AKDCalcuttaNews.in@SD
- Logo: https://ltsk-cdn.s3.eu-west-1.amazonaws.com/jumpstart/Temp_Live/cdn/HLS/Channel/transparentImages/Calcutta%20News.png
- Group: IN | News
- Stream: https://live.legitpro.co.in/cnnnews/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.885s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Akhon Kolkata KBCT
- EXTINF: #EXTINF:-1 tvg-id="AkhonKolkata.in@SD" tvg-name="Akhon Kolkata KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/ekhonkolkata.png" group-title="IN | News",Akhon Kolkata KBCT
- tvg-name: Akhon Kolkata KBCT
- tvg-id: AkhonKolkata.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/ekhonkolkata.png
- Group: IN | News
- Stream: https://server.playontv.in/ekhonkolkata/ekhonkolkata/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.986s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Ananda Barta KBCT
- EXTINF: #EXTINF:-1 tvg-id="AnandaBarta.in@SD" tvg-name="Ananda Barta KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Anand_Barta.png" group-title="IN | News",Ananda Barta KBCT
- tvg-name: Ananda Barta KBCT
- tvg-id: AnandaBarta.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Anand_Barta.png
- Group: IN | News
- Stream: https://account19.livebox.co.in/Anandabarta2hls/live.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.981s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ANB News KBCT
- EXTINF: #EXTINF:-1 tvg-id="ANBNews.in@SD" tvg-name="ANB News KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ANB_NEWS/images/LOGO_HD/image.png" group-title="IN | News",ANB News KBCT
- tvg-name: ANB News KBCT
- tvg-id: ANBNews.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ANB_NEWS/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/anb/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.177s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Anjali TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="AnjaliTV.in@SD" tvg-name="Anjali TV KBCT" tvg-logo="https://play-lh.googleusercontent.com/VWNeFRQ9uppvZmcO_qVulTHYC8hXd92d3D9Yqbx_UrlTl4trL9AxwmqCrsXmGfN8VS9A_T185BwdVY5O-TTQly4=w1200" group-title="IN | News",Anjali TV KBCT
- tvg-name: Anjali TV KBCT
- tvg-id: AnjaliTV.in@SD
- Logo: https://play-lh.googleusercontent.com/VWNeFRQ9uppvZmcO_qVulTHYC8hXd92d3D9Yqbx_UrlTl4trL9AxwmqCrsXmGfN8VS9A_T185BwdVY5O-TTQly4=w1200
- Group: IN | News
- Stream: https://mumbai-edge.smartplaytv.in/AnjaliTV/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.896s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## APN KBCT
- EXTINF: #EXTINF:-1 tvg-id="APN.in@SD" tvg-name="APN KBCT" tvg-logo="https://ltsk-cdn.s3.eu-west-1.amazonaws.com/jumpstart/Temp_Live/cdn/HLS/Channel/transparentImages/APN.png" group-title="IN | News",APN KBCT
- tvg-name: APN KBCT
- tvg-id: APN.in@SD
- Logo: https://ltsk-cdn.s3.eu-west-1.amazonaws.com/jumpstart/Temp_Live/cdn/HLS/Channel/transparentImages/APN.png
- Group: IN | News
- Stream: https://d1msejlow1t3l4.cloudfront.net/fta/apnnews/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.037s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Argus News KBCT
- EXTINF: #EXTINF:-1 tvg-id="ArgusNews.in@SD" tvg-name="Argus News KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ARGUS/images/LOGO_HD/image.png" group-title="IN | News",Argus News KBCT
- tvg-name: Argus News KBCT
- tvg-id: ArgusNews.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ARGUS/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://d1msejlow1t3l4.cloudfront.net/fta/argusnews/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.026s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Asian News KBCT
- EXTINF: #EXTINF:-1 tvg-id="AsianNews.in@SD" tvg-name="Asian News KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Asian_News.png" group-title="IN | News",Asian News KBCT
- tvg-name: Asian News KBCT
- tvg-id: AsianNews.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Asian_News.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/asiannews/index.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Asianet News KBCT
- EXTINF: #EXTINF:-1 tvg-id="AsianetNews.in@SD" tvg-name="Asianet News KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ASIANET_NEWS/images/LOGO_HD/image.png" group-title="IN | News",Asianet News KBCT
- tvg-name: Asianet News KBCT
- tvg-id: AsianetNews.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ASIANET_NEWS/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://amg13737-amg13737c1-amgplt0016.playout.now3.amagi.tv/playlist/amg13737-amg13737c1-amgplt0016/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.137s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Asianet Suvarna News KBCT
- EXTINF: #EXTINF:-1 tvg-id="AsianetSuvarnaNews.in@SD" tvg-name="Asianet Suvarna News KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s142682_ld_h15_aa.png?lock=720x540" group-title="IN | News",Asianet Suvarna News KBCT
- tvg-name: Asianet Suvarna News KBCT
- tvg-id: AsianetSuvarnaNews.in@SD
- Logo: https://dtil.tmsimg.com/assets/s142682_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://asianet-prasarbharati.vgcdn.net/out/v1/bd05c931d9d94d288bbe455cc0f7e229/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.222s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Assam Talks KBCT
- EXTINF: #EXTINF:-1 tvg-id="AssamTalks.in@SD" tvg-name="Assam Talks KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s142683_ld_h15_aa.png?lock=720x540" group-title="IN | News",Assam Talks KBCT
- tvg-name: Assam Talks KBCT
- tvg-id: AssamTalks.in@SD
- Logo: https://dtil.tmsimg.com/assets/s142683_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/258/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.659s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Awaaz India TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="AwaazIndiaTV.in@SD" tvg-name="Awaaz India TV KBCT" tvg-logo="https://i.imgur.com/eKQs51V.png" group-title="IN | News",Awaaz India TV KBCT
- tvg-name: Awaaz India TV KBCT
- tvg-id: AwaazIndiaTV.in@SD
- Logo: https://i.imgur.com/eKQs51V.png
- Group: IN | News
- Stream: https://awaazindia.livebox.co.in/AwaazIndaTVhls/Live.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.938s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Bangla Jago KBCT
- EXTINF: #EXTINF:-1 tvg-id="BanglaJago.in@SD" tvg-name="Bangla Jago KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Bangla_Jago.png" group-title="IN | News",Bangla Jago KBCT
- tvg-name: Bangla Jago KBCT
- tvg-id: BanglaJago.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Bangla_Jago.png
- Group: IN | News
- Stream: https://banglajagotv.livebox.co.in/banglajagohls/24x7.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.929s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Bansal News KBCT
- EXTINF: #EXTINF:-1 tvg-id="BansalNews.in@SD" tvg-name="Bansal News KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_BANSAL_NEWS/images/LOGO_HD/image.png" group-title="IN | News",Bansal News KBCT
- tvg-name: Bansal News KBCT
- tvg-id: BansalNews.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_BANSAL_NEWS/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/4f8d92312b9a4783bbd706cf7ed86085/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.125s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Bharat Express KBCT
- EXTINF: #EXTINF:-1 tvg-id="BharatExpress.in@SD" tvg-name="Bharat Express KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_BHARAT_EXPRESS/images/LOGO_HD/image.png" group-title="IN | News",Bharat Express KBCT
- tvg-name: Bharat Express KBCT
- tvg-id: BharatExpress.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_BHARAT_EXPRESS/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/bharatexpress/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.095s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Bharat24 KBCT
- EXTINF: #EXTINF:-1 tvg-id="Bharat24.in@SD" tvg-name="Bharat24 KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s142710_ld_h15_aa.png?lock=720x540" group-title="IN | News",Bharat24 KBCT
- tvg-name: Bharat24 KBCT
- tvg-id: Bharat24.in@SD
- Logo: https://dtil.tmsimg.com/assets/s142710_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/2774c390ad884e06a7b0257c8489e23d/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.178s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## BHI Channel KBCT
- EXTINF: #EXTINF:-1 tvg-id="BHIChannel.in@SD" tvg-name="BHI Channel KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/BHI.png" group-title="IN | News",BHI Channel KBCT
- tvg-name: BHI Channel KBCT
- tvg-id: BHIChannel.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/BHI.png
- Group: IN | News
- Stream: https://server.livelegitpro.in/bhichannel/bhichannel/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.661s
- Probe results: hls_manifest_child_and_segment_pass, http_404, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## BIG TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="BIGTV.in@SD" tvg-name="BIG TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Big_TV.png" group-title="IN | News",BIG TV KBCT
- tvg-name: BIG TV KBCT
- tvg-id: BIGTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Big_TV.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/bigtv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.484s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Big TV 24x7 KBCT
- EXTINF: #EXTINF:-1 tvg-id="BigTV24x7.in@SD" tvg-name="Big TV 24x7 KBCT" tvg-logo="https://i.postimg.cc/rpHrRxR5/big_tv_malayalam.png" group-title="IN | News",Big TV 24x7 KBCT
- tvg-name: Big TV 24x7 KBCT
- tvg-id: BigTV24x7.in@SD
- Logo: https://i.postimg.cc/rpHrRxR5/big_tv_malayalam.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/bigtvmalayalam/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.092s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## BSTV (India) KBCT
- EXTINF: #EXTINF:-1 tvg-id="BSTV.in@SD" tvg-name="BSTV (India) KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/BSTV.png" group-title="IN | News",BSTV (India) KBCT
- tvg-name: BSTV (India) KBCT
- tvg-id: BSTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/BSTV.png
- Group: IN | News
- Stream: https://samitaorigin.tangotv.in/BSTV/SAMITAORIGIN/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.9s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## BT TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="BTTV.in@SD" tvg-name="BT TV KBCT" tvg-logo="https://akm-img-a-in.tosshub.com/businesstoday/resource/img/best-bank-new.png" group-title="IN | News",BT TV KBCT
- tvg-name: BT TV KBCT
- tvg-id: BTTV.in@SD
- Logo: https://akm-img-a-in.tosshub.com/businesstoday/resource/img/best-bank-new.png
- Group: IN | News
- Stream: https://feeds.intoday.in/bttv/itgd.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.074s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## C-10 KBCT
- EXTINF: #EXTINF:-1 tvg-id="C10.in@SD" tvg-name="C-10 KBCT" tvg-logo="https://papaji.freetvindia.com/media/channels/C-10.png" group-title="IN | News",C-10 KBCT
- tvg-name: C-10 KBCT
- tvg-id: C10.in@SD
- Logo: https://papaji.freetvindia.com/media/channels/C-10.png
- Group: IN | News
- Stream: https://samitaorigin.tangotv.in/C10/SAMITAORIGIN/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.873s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Chardikla Gurbaani TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="ChardiklaGurbaaniTV.in@SD" tvg-name="Chardikla Gurbaani TV KBCT" tvg-logo="https://i.imgur.com/NXD8CPq.png" group-title="IN | News",Chardikla Gurbaani TV KBCT
- tvg-name: Chardikla Gurbaani TV KBCT
- tvg-id: ChardiklaGurbaaniTV.in@SD
- Logo: https://i.imgur.com/NXD8CPq.png
- Group: IN | News
- Stream: https://chardikalatimestv.gigabitcdn.net/in-chardikala/chardikala-gurbani-tv/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.353s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Chardikla Time TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="ChardiklaTimeTV.in@SD" tvg-name="Chardikla Time TV KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_CHARDIKLA_TIME_TV/images/LOGO_HD/image.png" group-title="IN | News",Chardikla Time TV KBCT
- tvg-name: Chardikla Time TV KBCT
- tvg-id: ChardiklaTimeTV.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_CHARDIKLA_TIME_TV/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://chardikalagurbanitv.gigabitcdn.net/in-chardikala/chardikala-timetv/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.32s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Chardikla Time TV North America KBCT
- EXTINF: #EXTINF:-1 tvg-id="ChardiklaTimeTVNorthAmerica.in@SD" tvg-name="Chardikla Time TV North America KBCT" tvg-logo="https://i.imgur.com/IUeMFey.jpg" group-title="IN | News",Chardikla Time TV North America KBCT
- tvg-name: Chardikla Time TV North America KBCT
- tvg-id: ChardiklaTimeTVNorthAmerica.in@SD
- Logo: https://i.imgur.com/IUeMFey.jpg
- Group: IN | News
- Stream: https://chardikalanorthamerica.gigabitcdn.net/in-chardikala/chardikala-north-usa/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.287s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## CNBC Awaaz KBCT
- EXTINF: #EXTINF:-1 tvg-id="CNBCAwaaz.in@SD" tvg-name="CNBC Awaaz KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/CNBCAwaaz.png" group-title="IN | News",CNBC Awaaz KBCT
- tvg-name: CNBC Awaaz KBCT
- tvg-id: CNBCAwaaz.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/CNBCAwaaz.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/CNBC_Awaaz_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.122s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## CNBC Bajar KBCT
- EXTINF: #EXTINF:-1 tvg-id="CNBCBajar.in@SD" tvg-name="CNBC Bajar KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/CNBCBajar.png" group-title="IN | News",CNBC Bajar KBCT
- tvg-name: CNBC Bajar KBCT
- tvg-id: CNBCBajar.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/CNBCBajar.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/CNBC_Bazaar_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.139s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## CNBC TV18 KBCT
- EXTINF: #EXTINF:-1 tvg-id="CNBCTV18.in@SD" tvg-name="CNBC TV18 KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/CNBCTV18.png" group-title="IN | News",CNBC TV18 KBCT
- tvg-name: CNBC TV18 KBCT
- tvg-id: CNBCTV18.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/CNBCTV18.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/CNBC_TV18_NW18_MOB/output01/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.164s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## CNBC TV18 Prime HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="CNBCTV18PrimeHD.in@SD" tvg-name="CNBC TV18 Prime HD KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/CNBCTV18Prime.png" group-title="IN | News",CNBC TV18 Prime HD KBCT
- tvg-name: CNBC TV18 Prime HD KBCT
- tvg-id: CNBCTV18PrimeHD.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/CNBCTV18Prime.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/CNBC_Tv18_Prime_HD_NW18_MOB/output01/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.24s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Cnews Bharat KBCT
- EXTINF: #EXTINF:-1 tvg-id="CnewsBharat.in@SD" tvg-name="Cnews Bharat KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/C_News_Bharat.png" group-title="IN | News",Cnews Bharat KBCT
- tvg-name: Cnews Bharat KBCT
- tvg-id: CnewsBharat.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/C_News_Bharat.png
- Group: IN | News
- Stream: https://legitpro.co.in/cnews/cnews/index.fmp4.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.539s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## CNN News 18 KBCT
- EXTINF: #EXTINF:-1 tvg-id="CNNNews18.in@SD" tvg-name="CNN News 18 KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s142747_ld_h15_aa.png?lock=720x540" group-title="IN | News",CNN News 18 KBCT
- tvg-name: CNN News 18 KBCT
- tvg-id: CNNNews18.in@SD
- Logo: https://dtil.tmsimg.com/assets/s142747_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/CNN_News18_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.133s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## CTVN AKD Plus KBCT
- EXTINF: #EXTINF:-1 tvg-id="CTVNAKDPlus.in@SD" tvg-name="CTVN AKD Plus KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s142754_ld_h15_aa.png?lock=720x540" group-title="IN | News",CTVN AKD Plus KBCT
- tvg-name: CTVN AKD Plus KBCT
- tvg-id: CTVNAKDPlus.in@SD
- Logo: https://dtil.tmsimg.com/assets/s142754_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://live.legitpro.co.in/ctvnakdplus/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.87s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## CVR English KBCT
- EXTINF: #EXTINF:-1 tvg-id="CVREnglish.in@SD" tvg-name="CVR English KBCT" tvg-logo="https://i.imgur.com/k0WTQKi.png" group-title="IN | News",CVR English KBCT
- tvg-name: CVR English KBCT
- tvg-id: CVREnglish.in@SD
- Logo: https://i.imgur.com/k0WTQKi.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/425/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.193s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## CVR News KBCT
- EXTINF: #EXTINF:-1 tvg-id="CVRNews.in@SD" tvg-name="CVR News KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_CVR_NEWS/images/LOGO_HD/LOGO_HD_image.png" group-title="IN | News",CVR News KBCT
- tvg-name: CVR News KBCT
- tvg-id: CVRNews.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_CVR_NEWS/images/LOGO_HD/LOGO_HD_image.png
- Group: IN | News
- Stream: https://mumbai-edge.smartplaytv.in/CVRNews/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.945s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Daily Post TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="DailyPostTV.in@SD" tvg-name="Daily Post TV KBCT" tvg-logo="https://papaji.freetvindia.com/media/Daily_post.png" group-title="IN | News",Daily Post TV KBCT
- tvg-name: Daily Post TV KBCT
- tvg-id: DailyPostTV.in@SD
- Logo: https://papaji.freetvindia.com/media/Daily_post.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/dailypost/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.483s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## DD News HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="DDNews.in@HD" tvg-name="DD News HD KBCT" tvg-logo="https://ltsk-cdn.s3.eu-west-1.amazonaws.com/jumpstart/Temp_Live/cdn/HLS/Channel/transparentImages/DD%20News%20HD.png" group-title="IN | News",DD News HD KBCT
- tvg-name: DD News HD KBCT
- tvg-id: DDNews.in@HD
- Logo: https://ltsk-cdn.s3.eu-west-1.amazonaws.com/jumpstart/Temp_Live/cdn/HLS/Channel/transparentImages/DD%20News%20HD.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/117/117_0.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.794s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## DNN KBCT
- EXTINF: #EXTINF:-1 tvg-id="DNN.in@SD" tvg-name="DNN KBCT" tvg-logo="https://i.imgur.com/H5Kd0k6.png" group-title="IN | News",DNN KBCT
- tvg-name: DNN KBCT
- tvg-id: DNN.in@SD
- Logo: https://i.imgur.com/H5Kd0k6.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/592/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.863s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## DY 365 KBCT
- EXTINF: #EXTINF:-1 tvg-id="DY365.in@SD" tvg-name="DY 365 KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143015_ld_h15_aa.png?lock=720x540" group-title="IN | News",DY 365 KBCT
- tvg-name: DY 365 KBCT
- tvg-id: DY365.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143015_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://cdn.smartstream.video/smartstream-us/dy365/dy365/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.937s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Ekamra Bharat Odia KBCT
- EXTINF: #EXTINF:-1 tvg-id="EkamraBharatOdia.in@SD" tvg-name="Ekamra Bharat Odia KBCT" tvg-logo="https://jiotv.catchup.cdn.jio.com/dare_images/images/Ekamra_Bharat_Odia.png" group-title="IN | News",Ekamra Bharat Odia KBCT
- tvg-name: Ekamra Bharat Odia KBCT
- tvg-id: EkamraBharatOdia.in@SD
- Logo: https://jiotv.catchup.cdn.jio.com/dare_images/images/Ekamra_Bharat_Odia.png
- Group: IN | News
- Stream: https://live.ekamraott.com/bharat/bharat/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.959s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ETV Andhra Pradesh KBCT
- EXTINF: #EXTINF:-1 tvg-id="ETVAndhraPradesh.in@SD" tvg-name="ETV Andhra Pradesh KBCT" tvg-logo="https://i.imgur.com/pFNCRnf.png" group-title="IN | News",ETV Andhra Pradesh KBCT
- tvg-name: ETV Andhra Pradesh KBCT
- tvg-id: ETVAndhraPradesh.in@SD
- Logo: https://i.imgur.com/pFNCRnf.png
- Group: IN | News
- Stream: https://dydgqt7gwzwgp.cloudfront.net/v1/fbb2721f72d04c66a545fee9ca8c728c/airtFED4D.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.192s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ETV News KBCT
- EXTINF: #EXTINF:-1 tvg-id="ETVNews.in@HD" tvg-name="ETV News KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/ETV_News.png" group-title="IN | News",ETV News KBCT
- tvg-name: ETV News KBCT
- tvg-id: ETVNews.in@HD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/ETV_News.png
- Group: IN | News
- Stream: https://cc-3448kp65yhc5w.akamaized.net/WWBI/Amagi/ETV_News_IN/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.26s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ETV Telangana KBCT
- EXTINF: #EXTINF:-1 tvg-id="ETVTelangana.in@SD" tvg-name="ETV Telangana KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143032_ld_h15_aa.png?lock=720x540" group-title="IN | News",ETV Telangana KBCT
- tvg-name: ETV Telangana KBCT
- tvg-id: ETVTelangana.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143032_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://d2iclbsmm559pr.cloudfront.net/7dda7e8e5e4a49ff9ac6e6e78a5e6ae0/etv0NXKE.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.125s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## First India News KBCT
- EXTINF: #EXTINF:-1 tvg-id="FirstIndiaNews.in@SD" tvg-name="First India News KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_FIRST_INDIA_NEWS_RAJASTHAN/images/LOGO_HD/image.png" group-title="IN | News",First India News KBCT
- tvg-name: First India News KBCT
- tvg-id: FirstIndiaNews.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_FIRST_INDIA_NEWS_RAJASTHAN/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/596/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.711s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Gem TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="GemTV.in@SD" tvg-name="Gem TV KBCT" tvg-logo="https://gemlive.tv/wp-content/uploads/2024/01/final-logo.png" group-title="IN | News",Gem TV KBCT
- tvg-name: Gem TV KBCT
- tvg-id: GemTV.in@SD
- Logo: https://gemlive.tv/wp-content/uploads/2024/01/final-logo.png
- Group: IN | News
- Stream: https://gemtv.circle7stream.com/gem/fcce47a8559e30755582c396ce7fce9e.sdp/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.365s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Global India KBCT
- EXTINF: #EXTINF:-1 tvg-id="GlobalIndia.in@SD" tvg-name="Global India KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Global_India.png" group-title="IN | News",Global India KBCT
- tvg-name: Global India KBCT
- tvg-id: GlobalIndia.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Global_India.png
- Group: IN | News
- Stream: https://server.livelegitpro.in/globalindiatv/globalindiatv/video.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.861s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Global Punjab KBCT
- EXTINF: #EXTINF:-1 tvg-id="GlobalPunjab.in@SD" tvg-name="Global Punjab KBCT" tvg-logo="https://i.imgur.com/WDLqcWW.png" group-title="IN | News",Global Punjab KBCT
- tvg-name: Global Punjab KBCT
- tvg-id: GlobalPunjab.in@SD
- Logo: https://i.imgur.com/WDLqcWW.png
- Group: IN | News
- Stream: https://server.livelegitpro.in/globalpunjab/globalpunjab/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.823s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Globe TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="GlobeTV.in@SD" tvg-name="Globe TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Globe_TV.png" group-title="IN | News",Globe TV KBCT
- tvg-name: Globe TV KBCT
- tvg-id: GlobeTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Globe_TV.png
- Group: IN | News
- Stream: https://mumbai-edge.smartplaytv.in/GlobeTV/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.826s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Good News Today KBCT
- EXTINF: #EXTINF:-1 tvg-id="GoodNewsToday.in@SD" tvg-name="Good News Today KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_GOOD_NEWS_TODAY/images/LOGO_HD/image.png" group-title="IN | News",Good News Today KBCT
- tvg-name: Good News Today KBCT
- tvg-id: GoodNewsToday.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_GOOD_NEWS_TODAY/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://d2lk5u59tns74c.cloudfront.net/out/v1/75f3183e143240a29fbddd502a6a3f8d/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.097s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## GS TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="GSTV.in@SD" tvg-name="GS TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/GS_TV.png" group-title="IN | News",GS TV KBCT
- tvg-name: GS TV KBCT
- tvg-id: GSTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/GS_TV.png
- Group: IN | News
- Stream: https://cdnplay.peanutsquare.com/560828843292539228453915.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.703s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## GTC News KBCT
- EXTINF: #EXTINF:-1 tvg-id="GTCNews.in@SD" tvg-name="GTC News KBCT" tvg-logo="https://www.thegtcnetwork.com/gtc-news.png" group-title="IN | News",GTC News KBCT
- tvg-name: GTC News KBCT
- tvg-id: GTCNews.in@SD
- Logo: https://www.thegtcnetwork.com/gtc-news.png
- Group: IN | News
- Stream: https://gtc.ottlive.co.in/gtcnews/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.677s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Guarantee News KBCT
- EXTINF: #EXTINF:-1 tvg-id="GuaranteeNews.in@SD" tvg-name="Guarantee News KBCT" tvg-logo="https://media.licdn.com/dms/image/v2/D560BAQHYZzbGJ7ViZA/company-logo_200_200/company-logo_200_200/0/1728031377890?e=2147483647&v=beta&t=bIsZgNUCcg0M_-Zqeu5wKYgBt_1-pI798X9lP5CxhTM" group-title="IN | News",Guarantee News KBCT
- tvg-name: Guarantee News KBCT
- tvg-id: GuaranteeNews.in@SD
- Logo: https://media.licdn.com/dms/image/v2/D560BAQHYZzbGJ7ViZA/company-logo_200_200/company-logo_200_200/0/1728031377890?e=2147483647&v=beta&t=bIsZgNUCcg0M_-Zqeu5wKYgBt_1-pI798X9lP5CxhTM
- Group: IN | News
- Stream: https://guaranteenews.in:8443/live/gnews/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.752s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Gujarat First KBCT
- EXTINF: #EXTINF:-1 tvg-id="GujaratFirst.in@SD" tvg-name="Gujarat First KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Gujarat_First_24x7.png" group-title="IN | News",Gujarat First KBCT
- tvg-name: Gujarat First KBCT
- tvg-id: GujaratFirst.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Gujarat_First_24x7.png
- Group: IN | News
- Stream: https://live1.ottlive.co.in/gujaratfirst/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.837s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Gulistan News KBCT
- EXTINF: #EXTINF:-1 tvg-id="GulistanNews.in@SD" tvg-name="Gulistan News KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143097_ld_h15_aa.png?lock=720x540" group-title="IN | News",Gulistan News KBCT
- tvg-name: Gulistan News KBCT
- tvg-id: GulistanNews.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143097_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/030a117c40d84ca99ac8927d3e2a1eec/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.174s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Har Khabar KBCT
- EXTINF: #EXTINF:-1 tvg-id="HarKhabar.in@SD" tvg-name="Har Khabar KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_HARKHABAR/images/LOGO_HD/LOGO_HD_image.png" group-title="IN | News",Har Khabar KBCT
- tvg-name: Har Khabar KBCT
- tvg-id: HarKhabar.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_HARKHABAR/images/LOGO_HD/LOGO_HD_image.png
- Group: IN | News
- Stream: https://samitaorigin.tangotv.in/HARKHABAR/SAMITAORIGIN/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.871s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Headlines Tripura KBCT
- EXTINF: #EXTINF:-1 tvg-id="HeadlinesTripura.in@SD" tvg-name="Headlines Tripura KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Headlines_Tripura.png" group-title="IN | News",Headlines Tripura KBCT
- tvg-name: Headlines Tripura KBCT
- tvg-id: HeadlinesTripura.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Headlines_Tripura.png
- Group: IN | News
- Stream: https://distro.ottlive.co.in/headlinestripura/headlinestripura/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.533s
- Probe results: hls_manifest_child_and_segment_pass, http_404, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## High News KBCT
- EXTINF: #EXTINF:-1 tvg-id="HighNews.in@SD" tvg-name="High News KBCT" tvg-logo="https://pbs.twimg.com/profile_images/1104268476858937351/USUT4ykS_400x400.png" group-title="IN | News",High News KBCT
- tvg-name: High News KBCT
- tvg-id: HighNews.in@SD
- Logo: https://pbs.twimg.com/profile_images/1104268476858937351/USUT4ykS_400x400.png
- Group: IN | News
- Stream: https://highmedia.livebox.co.in/HIGHNEWShls/LIVE.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.407s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Hindi Khabar KBCT
- EXTINF: #EXTINF:-1 tvg-id="HindiKhabar.in@SD" tvg-name="Hindi Khabar KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_HINDI_KHABAR/images/LOGO_HD/image.png" group-title="IN | News",Hindi Khabar KBCT
- tvg-name: Hindi Khabar KBCT
- tvg-id: HindiKhabar.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_HINDI_KHABAR/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://livingindiaottlive.akamaized.net/hindikhabar/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.452s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## HMTV (India) KBCT
- EXTINF: #EXTINF:-1 tvg-id="HMTV.in@SD" tvg-name="HMTV (India) KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143136_ld_h15_aa.png?lock=720x540" group-title="IN | News",HMTV (India) KBCT
- tvg-name: HMTV (India) KBCT
- tvg-id: HMTV.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143136_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/280/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.876s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Hornbill TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="HornbillTV.in@SD" tvg-name="Hornbill TV KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_HORNBILL/images/LOGO_HD/image.png" group-title="IN | News",Hornbill TV KBCT
- tvg-name: Hornbill TV KBCT
- tvg-id: HornbillTV.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_HORNBILL/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/710/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.781s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## IBC 24 KBCT
- EXTINF: #EXTINF:-1 tvg-id="IBC24.in@SD" tvg-name="IBC 24 KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_IBC24/images/LOGO_HD/image.png" group-title="IN | News",IBC 24 KBCT
- tvg-name: IBC 24 KBCT
- tvg-id: IBC24.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_IBC24/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/0bfbd0b9de7f4407949202296560c0fe/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.097s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## IN 24 News KBCT
- EXTINF: #EXTINF:-1 tvg-id="IN24News.in@SD" tvg-name="IN 24 News KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/in24news.png" group-title="IN | News",IN 24 News KBCT
- tvg-name: IN 24 News KBCT
- tvg-id: IN24News.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/in24news.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/in24news/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.482s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## India Ahead KBCT
- EXTINF: #EXTINF:-1 tvg-id="IndiaAhead.in@SD" tvg-name="India Ahead KBCT" tvg-logo="https://i.imgur.com/hBkTmf9.png" group-title="IN | News",India Ahead KBCT
- tvg-name: India Ahead KBCT
- tvg-id: IndiaAhead.in@SD
- Logo: https://i.imgur.com/hBkTmf9.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/269/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.89s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## India Daily Live KBCT
- EXTINF: #EXTINF:-1 tvg-id="IndiaDailyLive.in@SD" tvg-name="India Daily Live KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/India_Daily_24x7.png" group-title="IN | News",India Daily Live KBCT
- tvg-name: India Daily Live KBCT
- tvg-id: IndiaDailyLive.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/India_Daily_24x7.png
- Group: IN | News
- Stream: https://indiadaily.ottlive.co.in/indiadailylive/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.356s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## India News KBCT
- EXTINF: #EXTINF:-1 tvg-id="IndiaNews.in@SD" tvg-name="India News KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143190_ld_h15_aa.png?lock=720x540" group-title="IN | News",India News KBCT
- tvg-name: India News KBCT
- tvg-id: IndiaNews.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143190_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://fta.ektv.in/live/297/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.737s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## India News Gujarati KBCT
- EXTINF: #EXTINF:-1 tvg-id="IndiaNewsGujarati.in@SD" tvg-name="India News Gujarati KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/India_News_Gujarat.png" group-title="IN | News",India News Gujarati KBCT
- tvg-name: India News Gujarati KBCT
- tvg-id: IndiaNewsGujarati.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/India_News_Gujarat.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/339/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.894s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## India News Haryana KBCT
- EXTINF: #EXTINF:-1 tvg-id="IndiaNewsHaryana.in@SD" tvg-name="India News Haryana KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143192_ld_h15_aa.png?lock=720x540" group-title="IN | News",India News Haryana KBCT
- tvg-name: India News Haryana KBCT
- tvg-id: IndiaNewsHaryana.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143192_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://fta.ektv.in/live/590/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.778s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## India News Madhya Pradesh/Chhattisgarh KBCT
- EXTINF: #EXTINF:-1 tvg-id="IndiaNewsMadhyaPradeshChhattisgarh.in@SD" tvg-name="India News Madhya Pradesh/Chhattisgarh KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/India_News_MP.png" group-title="IN | News",India News Madhya Pradesh/Chhattisgarh KBCT
- tvg-name: India News Madhya Pradesh/Chhattisgarh KBCT
- tvg-id: IndiaNewsMadhyaPradeshChhattisgarh.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/India_News_MP.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/600/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.756s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## India News Punjab/Himachal KBCT
- EXTINF: #EXTINF:-1 tvg-id="IndiaNewsPunjabHimachal.in@SD" tvg-name="India News Punjab/Himachal KBCT" tvg-logo="https://i.imgur.com/Mu1MPvt.png" group-title="IN | News",India News Punjab/Himachal KBCT
- tvg-name: India News Punjab/Himachal KBCT
- tvg-id: IndiaNewsPunjabHimachal.in@SD
- Logo: https://i.imgur.com/Mu1MPvt.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/642/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.708s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## India News Rajasthan KBCT
- EXTINF: #EXTINF:-1 tvg-id="IndiaNewsRajasthan.in@SD" tvg-name="India News Rajasthan KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/India_News_Rajasthan.png" group-title="IN | News",India News Rajasthan KBCT
- tvg-name: India News Rajasthan KBCT
- tvg-id: IndiaNewsRajasthan.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/India_News_Rajasthan.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/601/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.824s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## India News Uttar Pradesh KBCT
- EXTINF: #EXTINF:-1 tvg-id="IndiaNewsUttarPradesh.in@SD" tvg-name="India News Uttar Pradesh KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/India_News_UP.png" group-title="IN | News",India News Uttar Pradesh KBCT
- tvg-name: India News Uttar Pradesh KBCT
- tvg-id: IndiaNewsUttarPradesh.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/India_News_UP.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/304/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.774s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## India TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="IndiaTV.in@SD" tvg-name="India TV KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_INDIA_TV/images/LOGO_HD/image.png" group-title="IN | News",India TV KBCT
- tvg-name: India TV KBCT
- tvg-id: IndiaTV.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_INDIA_TV/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://vg-indiatv-waves.vgcdn.net/vglive-sk-394591/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.266s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## India TV Speed News KBCT
- EXTINF: #EXTINF:-1 tvg-id="IndiaTVSpeedNews.in@HD" tvg-name="India TV Speed News KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_INDIA_TV_SPEED_NEWS/images/LOGO_HD/image.png" group-title="IN | News",India TV Speed News KBCT
- tvg-name: India TV Speed News KBCT
- tvg-id: IndiaTVSpeedNews.in@HD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_INDIA_TV_SPEED_NEWS/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://cc-lyf4c0hwzg5dd.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-lyf4c0hwzg5dd/v1/vglive-sk-479089/main.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.392s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## India Voice KBCT
- EXTINF: #EXTINF:-1 tvg-id="IndiaVoice.in@SD" tvg-name="India Voice KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/India_Voice.png" group-title="IN | News",India Voice KBCT
- tvg-name: India Voice KBCT
- tvg-id: IndiaVoice.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/India_Voice.png
- Group: IN | News
- Stream: https://d1msejlow1t3l4.cloudfront.net/fta/indiavoice/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.028s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## INews KBCT
- EXTINF: #EXTINF:-1 tvg-id="INews.in@SD" tvg-name="INews KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/I_News.png" group-title="IN | News",INews KBCT
- tvg-name: INews KBCT
- tvg-id: INews.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/I_News.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/411/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.069s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## INH 24x7 KBCT
- EXTINF: #EXTINF:-1 tvg-id="INH24x7.in@SD" tvg-name="INH 24x7 KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_INH_24X7/images/LOGO_HD/image.png" group-title="IN | News",INH 24x7 KBCT
- tvg-name: INH 24x7 KBCT
- tvg-id: INH24x7.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_INH_24X7/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/99/99_0.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.728s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Jai Maharashtra KBCT
- EXTINF: #EXTINF:-1 tvg-id="JaiMaharashtra.in@SD" tvg-name="Jai Maharashtra KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Jai_Maharashtra.png" group-title="IN | News",Jai Maharashtra KBCT
- tvg-name: Jai Maharashtra KBCT
- tvg-id: JaiMaharashtra.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Jai_Maharashtra.png
- Group: IN | News
- Stream: https://d1msejlow1t3l4.cloudfront.net/fta/jaimaharashtra/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.025s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Janta TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="JantaTV.in@SD" tvg-name="Janta TV KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_JANTA_TV/images/LOGO_HD/image.png" group-title="IN | News",Janta TV KBCT
- tvg-name: Janta TV KBCT
- tvg-id: JantaTV.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_JANTA_TV/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/106/106_0.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.803s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Jantantra TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="JantantraTV.in@SD" tvg-name="Jantantra TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Jantantra.png" group-title="IN | News",Jantantra TV KBCT
- tvg-name: Jantantra TV KBCT
- tvg-id: JantantraTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Jantantra.png
- Group: IN | News
- Stream: https://d1msejlow1t3l4.cloudfront.net/fta/jantantratv/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.025s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## JK 24x7 News KBCT
- EXTINF: #EXTINF:-1 tvg-id="JK24x7News.in@SD" tvg-name="JK 24x7 News KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143237_ld_h9_aa.png?lock=720x540" group-title="IN | News",JK 24x7 News KBCT
- tvg-name: JK 24x7 News KBCT
- tvg-id: JK24x7News.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143237_ld_h9_aa.png?lock=720x540
- Group: IN | News
- Stream: https://samitaorigin.tangotv.in/JKL24X7NEWS/SAMITAORIGIN/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.807s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## K News India KBCT
- EXTINF: #EXTINF:-1 tvg-id="KNewsIndia.in@SD" tvg-name="K News India KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/K_News_India.png" group-title="IN | News",K News India KBCT
- tvg-name: K News India KBCT
- tvg-id: KNewsIndia.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/K_News_India.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/100/100_0.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.72s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Kadak KBCT
- EXTINF: #EXTINF:-1 tvg-id="Kadak.in@SD" tvg-name="Kadak KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Kadak.png" group-title="IN | News",Kadak KBCT
- tvg-name: Kadak KBCT
- tvg-id: Kadak.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Kadak.png
- Group: IN | News
- Stream: https://n18syndication.akamaized.net/bpk-tv/Kadak_NW18_MOB/output01/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.246s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Kairali News KBCT
- EXTINF: #EXTINF:-1 tvg-id="KairaliNews.in@SD" tvg-name="Kairali News KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143246_ld_h15_aa.png?lock=720x540" group-title="IN | News",Kairali News KBCT
- tvg-name: Kairali News KBCT
- tvg-id: KairaliNews.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143246_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/1469/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.022s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Kalaignar Seithigal KBCT
- EXTINF: #EXTINF:-1 tvg-id="KalaignarSeithigal.in@SD" tvg-name="Kalaignar Seithigal KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143769_ld_h15_aa.png?lock=720x540" group-title="IN | News",Kalaignar Seithigal KBCT
- tvg-name: Kalaignar Seithigal KBCT
- tvg-id: KalaignarSeithigal.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143769_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/in/YuppTV/KalaignarSeithigal.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.046s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Kalinga TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="KalingaTV.in@SD" tvg-name="Kalinga TV KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_KALINGA_TV/images/LOGO_HD/image.png" group-title="IN | News",Kalinga TV KBCT
- tvg-name: Kalinga TV KBCT
- tvg-id: KalingaTV.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_KALINGA_TV/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://server.thelegitpro.in/kalingatv/kalingatv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.924s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Kanak News KBCT
- EXTINF: #EXTINF:-1 tvg-id="KanakNews.in@SD" tvg-name="Kanak News KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_KANAK_NEWS/images/LOGO_HD/image.png" group-title="IN | News",Kanak News KBCT
- tvg-name: Kanak News KBCT
- tvg-id: KanakNews.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_KANAK_NEWS/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://d1msejlow1t3l4.cloudfront.net/fta/kanaknews/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.024s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Kannur Vision KBCT
- EXTINF: #EXTINF:-1 tvg-id="KannurVision.in@SD" tvg-name="Kannur Vision KBCT" tvg-logo="https://i.imgur.com/FCXqPer.png" group-title="IN | News",Kannur Vision KBCT
- tvg-name: Kannur Vision KBCT
- tvg-id: KannurVision.in@SD
- Logo: https://i.imgur.com/FCXqPer.png
- Group: IN | News
- Stream: https://stream.logichost.in/kannurvision/live/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.669s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Karnataka News Beat KBCT
- EXTINF: #EXTINF:-1 tvg-id="KarnatakaNewsBeat.in@SD" tvg-name="Karnataka News Beat KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/newsbeatkarnataka.png" group-title="IN | News",Karnataka News Beat KBCT
- tvg-name: Karnataka News Beat KBCT
- tvg-id: KarnatakaNewsBeat.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/newsbeatkarnataka.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/newsbeatkarnataka/index.m3u8
- Tier: UNCERTAIN (1/3 passed)
- Average latency: 0.028s
- Probe results: http_404, http_404, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Kashish News KBCT
- EXTINF: #EXTINF:-1 tvg-id="KashishNews.in@SD" tvg-name="Kashish News KBCT" tvg-logo="https://i.imgur.com/qfINs2r.png" group-title="IN | News",Kashish News KBCT
- tvg-name: Kashish News KBCT
- tvg-id: KashishNews.in@SD
- Logo: https://i.imgur.com/qfINs2r.png
- Group: IN | News
- Stream: https://d1msejlow1t3l4.cloudfront.net/fta/kashishnews/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.024s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## KBP Times KBCT
- EXTINF: #EXTINF:-1 tvg-id="KBPTimes.in@SD" tvg-name="KBP Times KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/KBPTimes.png" group-title="IN | News",KBP Times KBCT
- tvg-name: KBP Times KBCT
- tvg-id: KBPTimes.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/KBPTimes.png
- Group: IN | News
- Stream: https://kbpnews.cloud/Kbptimes/Kbptimeslive/video.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.7s
- Probe results: hls_manifest_child_and_segment_pass, http_404, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Khabar Fast KBCT
- EXTINF: #EXTINF:-1 tvg-id="KhabarFast.in@SD" tvg-name="Khabar Fast KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Khabar_Fast.png" group-title="IN | News",Khabar Fast KBCT
- tvg-name: Khabar Fast KBCT
- tvg-id: KhabarFast.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Khabar_Fast.png
- Group: IN | News
- Stream: https://d2gvyg6lvauoko.cloudfront.net/230226/khabarfast/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b
- Tier: STRONG (3/3 passed)
- Average latency: 0.262s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Khabrain Abhi Tak KBCT
- EXTINF: #EXTINF:-1 tvg-id="KhabrainAbhiTak.in@SD" tvg-name="Khabrain Abhi Tak KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143262_ld_h15_aa.png?lock=720x540" group-title="IN | News",Khabrain Abhi Tak KBCT
- tvg-name: Khabrain Abhi Tak KBCT
- tvg-id: KhabrainAbhiTak.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143262_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://fta.ektv.in/live/308/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.713s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Kolkata TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="KolkataTV.in@SD" tvg-name="Kolkata TV KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143271_ld_h15_aa.png?lock=720x540" group-title="IN | News",Kolkata TV KBCT
- tvg-name: Kolkata TV KBCT
- tvg-id: KolkataTV.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143271_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://cdn.ottlive.co.in/kolkatatv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.42s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Live Times KBCT
- EXTINF: #EXTINF:-1 tvg-id="LiveTimes.in@SD" tvg-name="Live Times KBCT" tvg-logo="https://www.livetimes.news/wp-content/uploads/2021/11/LT-logoConverted-01.png" group-title="IN | News",Live Times KBCT
- tvg-name: Live Times KBCT
- tvg-id: LiveTimes.in@SD
- Logo: https://www.livetimes.news/wp-content/uploads/2021/11/LT-logoConverted-01.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/livetimetv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.092s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Living India News KBCT
- EXTINF: #EXTINF:-1 tvg-id="LivingIndiaNews.in@SD" tvg-name="Living India News KBCT" tvg-logo="https://i.imgur.com/YikaJvd.png" group-title="IN | News",Living India News KBCT
- tvg-name: Living India News KBCT
- tvg-id: LivingIndiaNews.in@SD
- Logo: https://i.imgur.com/YikaJvd.png
- Group: IN | News
- Stream: https://livingindia.ottlive.co.in/livingindia/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.365s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Lokmat Bharat KBCT
- EXTINF: #EXTINF:-1 tvg-id="LokmatBharat.in@SD" tvg-name="Lokmat Bharat KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/lokmatbharat.png" group-title="IN | News",Lokmat Bharat KBCT
- tvg-name: Lokmat Bharat KBCT
- tvg-id: LokmatBharat.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/lokmatbharat.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/lokmatbharat/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.492s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Lokshahi News KBCT
- EXTINF: #EXTINF:-1 tvg-id="LokshahiNews.in@SD" tvg-name="Lokshahi News KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_LOKSHAHI/images/LOGO_HD/image.png" group-title="IN | News",Lokshahi News KBCT
- tvg-name: Lokshahi News KBCT
- tvg-id: LokshahiNews.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_LOKSHAHI/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://mumt05.tangotv.in/87NeALx2LOKSAAHI/index.m3u8
- Tier: UNCERTAIN (1/3 passed)
- Average latency: 0.271s
- Probe results: http_404, hls_manifest_child_and_segment_pass, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## M Nadu TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="MNaduTV.in@SD" tvg-name="M Nadu TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/M_Nadu.png" group-title="IN | News",M Nadu TV KBCT
- tvg-name: M Nadu TV KBCT
- tvg-id: MNaduTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/M_Nadu.png
- Group: IN | News
- Stream: https://cloudcdnplayer.mslivestream.net/mslivecdn/mnadu/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.853s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Madhimugam TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="MadhimugamTV.in@SD" tvg-name="Madhimugam TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Madhimugam_TV.png" group-title="IN | News",Madhimugam TV KBCT
- tvg-name: Madhimugam TV KBCT
- tvg-id: MadhimugamTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Madhimugam_TV.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/711/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.012s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Mahaa News KBCT
- EXTINF: #EXTINF:-1 tvg-id="MahaaNews.in@SD" tvg-name="Mahaa News KBCT" tvg-logo="https://i.imgur.com/buT76vR.png" group-title="IN | News",Mahaa News KBCT
- tvg-name: Mahaa News KBCT
- tvg-id: MahaaNews.in@SD
- Logo: https://i.imgur.com/buT76vR.png
- Group: IN | News
- Stream: https://mumbai-edge.smartplaytv.in/MahaNews/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.573s
- Probe results: hls_manifest_child_and_segment_pass, http_404, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Mahua Khabar KBCT
- EXTINF: #EXTINF:-1 tvg-id="MahuaKhabar.in@SD" tvg-name="Mahua Khabar KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/mahuakhabar.png" group-title="IN | News",Mahua Khabar KBCT
- tvg-name: Mahua Khabar KBCT
- tvg-id: MahuaKhabar.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/mahuakhabar.png
- Group: IN | News
- Stream: https://cdn.ottlive.co.in/mahuakhabar/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.219s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Malai Murasu TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="MalaiMurasuTV.in@SD" tvg-name="Malai Murasu TV KBCT" tvg-logo="https://i.imgur.com/OC5TQxp.png" group-title="IN | News",Malai Murasu TV KBCT
- tvg-name: Malai Murasu TV KBCT
- tvg-id: MalaiMurasuTV.in@SD
- Logo: https://i.imgur.com/OC5TQxp.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/690/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.726s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Manorama News KBCT
- EXTINF: #EXTINF:-1 tvg-id="ManoramaNews.in@SD" tvg-name="Manorama News KBCT" tvg-logo="https://i.imgur.com/adjRrVx.png" group-title="IN | News",Manorama News KBCT
- tvg-name: Manorama News KBCT
- tvg-id: ManoramaNews.in@SD
- Logo: https://i.imgur.com/adjRrVx.png
- Group: IN | News
- Stream: https://mmtvlive3.akamaized.net/v1/master/673630b269b766886555eebfddd4f27f3de3ab50/mmtvAdCampaign3/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.8s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Mantavya News KBCT
- EXTINF: #EXTINF:-1 tvg-id="MantavyaNews.in@SD" tvg-name="Mantavya News KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Mantavya_News.png" group-title="IN | News",Mantavya News KBCT
- tvg-name: Mantavya News KBCT
- tvg-id: MantavyaNews.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Mantavya_News.png
- Group: IN | News
- Stream: https://d1msejlow1t3l4.cloudfront.net/fta/mantavya/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.034s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Mathrubhumi News KBCT
- EXTINF: #EXTINF:-1 tvg-id="MathrubhumiNews.in@SD" tvg-name="Mathrubhumi News KBCT" tvg-logo="https://i.imgur.com/diQftzP.png" group-title="IN | News",Mathrubhumi News KBCT
- tvg-name: Mathrubhumi News KBCT
- tvg-id: MathrubhumiNews.in@SD
- Logo: https://i.imgur.com/diQftzP.png
- Group: IN | News
- Stream: https://dn5yap910rvbg.cloudfront.net/live/mbnews/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.671s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Media One KBCT
- EXTINF: #EXTINF:-1 tvg-id="MediaOne.in@SD" tvg-name="Media One KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_MEDIA_ONE/images/LOGO_HD/image.png" group-title="IN | News",Media One KBCT
- tvg-name: Media One KBCT
- tvg-id: MediaOne.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_MEDIA_ONE/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/1481/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.115s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Media Vision Live TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="MediaVisionLiveTV.in@SD" tvg-name="Media Vision Live TV KBCT" tvg-logo="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjsJa22iI5c9DGIqWiFrzV3PC58wLh6i4rJSykKBZ7897Gn1diU_QfHepY8fLioJO8Ho6yGNhSrXPlBOy5_ySmNriX4dGGUe3HYLGdmBlMU6UWqSzEBE9S83OFrLCCUPfPXjHAZ7LqFj4ztHjIe0BTA70LmPo6rph3gTAUJHedjTemhZYli_bT-Xvl_PNlQ/s370/BrowserPreview_tmp.gif" group-title="IN | News",Media Vision Live TV KBCT
- tvg-name: Media Vision Live TV KBCT
- tvg-id: MediaVisionLiveTV.in@SD
- Logo: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjsJa22iI5c9DGIqWiFrzV3PC58wLh6i4rJSykKBZ7897Gn1diU_QfHepY8fLioJO8Ho6yGNhSrXPlBOy5_ySmNriX4dGGUe3HYLGdmBlMU6UWqSzEBE9S83OFrLCCUPfPXjHAZ7LqFj4ztHjIe0BTA70LmPo6rph3gTAUJHedjTemhZYli_bT-Xvl_PNlQ/s370/BrowserPreview_tmp.gif
- Group: IN | News
- Stream: https://183.giatvcdn.com/ssh101/ssh101/mvtv/chunks.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.15s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Media9 KBCT
- EXTINF: #EXTINF:-1 tvg-id="Media9.in@SD" tvg-name="Media9 KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Media9.png" group-title="IN | News",Media9 KBCT
- tvg-name: Media9 KBCT
- tvg-id: Media9.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Media9.png
- Group: IN | News
- Stream: https://media9news.akamaized.net/media9/hls/media9tv.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.468s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Mh 1 News KBCT
- EXTINF: #EXTINF:-1 tvg-id="Mh1News.in@SD" tvg-name="Mh 1 News KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143540_ld_h15_aa.png?lock=720x540" group-title="IN | News",Mh 1 News KBCT
- tvg-name: Mh 1 News KBCT
- tvg-id: Mh1News.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143540_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://fta.ektv.in/live/643/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.723s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Mirror Now KBCT
- EXTINF: #EXTINF:-1 tvg-id="MirrorNow.in@SD" tvg-name="Mirror Now KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_MIRROR_NOW/images/LOGO_HD/image.png" group-title="IN | News",Mirror Now KBCT
- tvg-name: Mirror Now KBCT
- tvg-id: MirrorNow.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_MIRROR_NOW/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://dai.google.com/linear/hls/event/ClPOullTQky5vGPf7fMZ8g/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.371s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Moon TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="MoonTV.in@SD" tvg-name="Moon TV KBCT" tvg-logo="https://i.imgur.com/3l25EZI.png" group-title="IN | News",Moon TV KBCT
- tvg-name: Moon TV KBCT
- tvg-id: MoonTV.in@SD
- Logo: https://i.imgur.com/3l25EZI.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/1121/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.984s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Munsif TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="MunsifTV.in@SD" tvg-name="Munsif TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Munsif_TV.png" group-title="IN | News",Munsif TV KBCT
- tvg-name: Munsif TV KBCT
- tvg-id: MunsifTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Munsif_TV.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/munsiftv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.484s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Nation News KBCT
- EXTINF: #EXTINF:-1 tvg-id="NationNews.in@SD" tvg-name="Nation News KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/nationnews.png" group-title="IN | News",Nation News KBCT
- tvg-name: Nation News KBCT
- tvg-id: NationNews.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/nationnews.png
- Group: IN | News
- Stream: https://server.playontv.in/nationnews/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.994s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Naxatra News Hindi KBCT
- EXTINF: #EXTINF:-1 tvg-id="NaxatraNewsHindi.in@SD" tvg-name="Naxatra News Hindi KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Naxatra_News_Hindi.png" group-title="IN | News",Naxatra News Hindi KBCT
- tvg-name: Naxatra News Hindi KBCT
- tvg-id: NaxatraNewsHindi.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Naxatra_News_Hindi.png
- Group: IN | News
- Stream: https://d2gvyg6lvauoko.cloudfront.net/230226/naxatranewshindi/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b
- Tier: STRONG (3/3 passed)
- Average latency: 0.222s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NE Bharat24 KBCT
- EXTINF: #EXTINF:-1 tvg-id="NEBharat24.in@SD" tvg-name="NE Bharat24 KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/NE_Bharat24.png" group-title="IN | News",NE Bharat24 KBCT
- tvg-name: NE Bharat24 KBCT
- tvg-id: NEBharat24.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/NE_Bharat24.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/nebharat24/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.478s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NE News KBCT
- EXTINF: #EXTINF:-1 tvg-id="NENews.in@SD" tvg-name="NE News KBCT" tvg-logo="https://i.imgur.com/L5GeJFb.png" group-title="IN | News",NE News KBCT
- tvg-name: NE News KBCT
- tvg-id: NENews.in@SD
- Logo: https://i.imgur.com/L5GeJFb.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/681/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.711s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News 1 India KBCT
- EXTINF: #EXTINF:-1 tvg-id="News1India.in@SD" tvg-name="News 1 India KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS_1_INDIA/images/LOGO_HD/image.png" group-title="IN | News",News 1 India KBCT
- tvg-name: News 1 India KBCT
- tvg-id: News1India.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS_1_INDIA/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/102/102_0.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.063s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News 11 KBCT
- EXTINF: #EXTINF:-1 tvg-id="News11.in@SD" tvg-name="News 11 KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/News11.png" group-title="IN | News",News 11 KBCT
- tvg-name: News 11 KBCT
- tvg-id: News11.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/News11.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/307/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.744s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News 1st KBCT
- EXTINF: #EXTINF:-1 tvg-id="News1st.in@SD" tvg-name="News 1st KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143587_ld_h15_aa.png?lock=720x540" group-title="IN | News",News 1st KBCT
- tvg-name: News 1st KBCT
- tvg-id: News1st.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143587_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://d1msejlow1t3l4.cloudfront.net/fta/News1st/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.025s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News 21 KBCT
- EXTINF: #EXTINF:-1 tvg-id="News21.in@SD" tvg-name="News 21 KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/News_21.png" group-title="IN | News",News 21 KBCT
- tvg-name: News 21 KBCT
- tvg-id: News21.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/News_21.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/news21/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.092s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News 24 (India) KBCT
- EXTINF: #EXTINF:-1 tvg-id="News24.in@SD" tvg-name="News 24 (India) KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s90009_ld_h15_aa.png?lock=720x540" group-title="IN | News",News 24 (India) KBCT
- tvg-name: News 24 (India) KBCT
- tvg-id: News24.in@SD
- Logo: https://dtil.tmsimg.com/assets/s90009_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://stream.ottlive.co.in/news24/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.096s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News 24 MP & Chhattisgarh KBCT
- EXTINF: #EXTINF:-1 tvg-id="News24MPChhattisgarh.in@SD" tvg-name="News 24 MP & Chhattisgarh KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS24_MPCG/images/LOGO_HD/image.png" group-title="IN | News",News 24 MP & Chhattisgarh KBCT
- tvg-name: News 24 MP & Chhattisgarh KBCT
- tvg-id: News24MPChhattisgarh.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS24_MPCG/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/303/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.723s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News 7 Tamil KBCT
- EXTINF: #EXTINF:-1 tvg-id="News7Tamil.in@SD" tvg-name="News 7 Tamil KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/News7_Tamil.png" group-title="IN | News",News 7 Tamil KBCT
- tvg-name: News 7 Tamil KBCT
- tvg-id: News7Tamil.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/News7_Tamil.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/1498/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.076s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News Capital Gujarat KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsCapitalGujarat.in@SD" tvg-name="News Capital Gujarat KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/NewsCapital_Gujarat.png" group-title="IN | News",News Capital Gujarat KBCT
- tvg-name: News Capital Gujarat KBCT
- tvg-id: NewsCapitalGujarat.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/NewsCapital_Gujarat.png
- Group: IN | News
- Stream: https://newscapital.com/hls/main4/stream.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.418s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News Daily 24 KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsDaily24.in@SD" tvg-name="News Daily 24 KBCT" tvg-logo="https://i.imgur.com/lT8rihP.png" group-title="IN | News",News Daily 24 KBCT
- tvg-name: News Daily 24 KBCT
- tvg-id: NewsDaily24.in@SD
- Logo: https://i.imgur.com/lT8rihP.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/316/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.759s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News India 24x7 KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsIndia24x7.in@SD" tvg-name="News India 24x7 KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG002N1TXH.png?lock=720x540" group-title="IN | News",News India 24x7 KBCT
- tvg-name: News India 24x7 KBCT
- tvg-id: NewsIndia24x7.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG002N1TXH.png?lock=720x540
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/273/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.619s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News J KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsJ.in@SD" tvg-name="News J KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/News_J.png" group-title="IN | News",News J KBCT
- tvg-name: News J KBCT
- tvg-id: NewsJ.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/News_J.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/1279/master.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## News Leader KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsLeader.in@SD" tvg-name="News Leader KBCT" tvg-logo="https://img-cdn.publive.online/fit-in/360x280/filters:format(webp)/newsleaderlive/media/agency_attachments/2026/04/15/2026-04-15t100517555z-news-leader-640-480-1-sarvajeet-singh-chauhan-2026-04-15-15-35-17.png" group-title="IN | News",News Leader KBCT
- tvg-name: News Leader KBCT
- tvg-id: NewsLeader.in@SD
- Logo: https://img-cdn.publive.online/fit-in/360x280/filters:format(webp)/newsleaderlive/media/agency_attachments/2026/04/15/2026-04-15t100517555z-news-leader-640-480-1-sarvajeet-singh-chauhan-2026-04-15-15-35-17.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/newsleader/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.095s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News Live KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsLive.in@SD" tvg-name="News Live KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS_LIVE/images/LOGO_HD/image.png" group-title="IN | News",News Live KBCT
- tvg-name: News Live KBCT
- tvg-id: NewsLive.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS_LIVE/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://mumt01.tangotv.in/O5aw8Zn3NEWSLIVE24X7/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.823s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News Live Bangla KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsLiveBangla.in@SD" tvg-name="News Live Bangla KBCT" tvg-logo="https://papaji.freetvindia.com/media/News_Live_Bangla.png" group-title="IN | News",News Live Bangla KBCT
- tvg-name: News Live Bangla KBCT
- tvg-id: NewsLiveBangla.in@SD
- Logo: https://papaji.freetvindia.com/media/News_Live_Bangla.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/10003/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.788s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News Malayalam 24x7 KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsMalayalam24x7.in@SD" tvg-name="News Malayalam 24x7 KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS_MALAYALAM_24X7/images/LOGO_HD/image.png" group-title="IN | News",News Malayalam 24x7 KBCT
- tvg-name: News Malayalam 24x7 KBCT
- tvg-id: NewsMalayalam24x7.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS_MALAYALAM_24X7/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://vglivessai.akamaized.net/ptnr-lg/title-News_Malayalam_LGIndia/us/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/23b1b63f-0419-4eb7-8816-d502a77d3f50/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.448s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News Marathi 24x7 KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsMarathi24x7.in@SD" tvg-name="News Marathi 24x7 KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/channel/cb84d7f7e19bcbfb9b6d664e7fb2adee.png" group-title="IN | News",News Marathi 24x7 KBCT
- tvg-name: News Marathi 24x7 KBCT
- tvg-id: NewsMarathi24x7.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/channel/cb84d7f7e19bcbfb9b6d664e7fb2adee.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/newsmarathi/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.088s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News Nation KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsNation.in@SD" tvg-name="News Nation KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143596_ld_h15_aa.png?lock=720x540" group-title="IN | News",News Nation KBCT
- tvg-name: News Nation KBCT
- tvg-id: NewsNation.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143596_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://cc-52950m0v2qv0p.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-52950m0v2qv0p/nntv/national/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.405s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News Nation 81 KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsNation81.in@SD" tvg-name="News Nation 81 KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/News_Nation_81.png" group-title="IN | News",News Nation 81 KBCT
- tvg-name: News Nation 81 KBCT
- tvg-id: NewsNation81.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/News_Nation_81.png
- Group: IN | News
- Stream: https://live.newsnation81.com/newsnation81/newsnation81/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.955s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News Only KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsOnly.in@SD" tvg-name="News Only KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/News_Only.png" group-title="IN | News",News Only KBCT
- tvg-name: News Only KBCT
- tvg-id: NewsOnly.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/News_Only.png
- Group: IN | News
- Stream: https://newsonly.kableone.com/newsonly/master.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_400, http_400, http_400
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## News State Maharashtra Goa KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsStateMaharashtraGoa.in@SD" tvg-name="News State Maharashtra Goa KBCT" tvg-logo="https://i.imgur.com/Wl8WMq1.jpg" group-title="IN | News",News State Maharashtra Goa KBCT
- tvg-name: News State Maharashtra Goa KBCT
- tvg-id: NewsStateMaharashtraGoa.in@SD
- Logo: https://i.imgur.com/Wl8WMq1.jpg
- Group: IN | News
- Stream: https://prasarbharti-nn.vidgyor.com/nntv/nnbrjh/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.573s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News State MP & CHG KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsStateMPCHG.in@SD" tvg-name="News State MP & CHG KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS_STATE_MADHYA_PRADESH_CHHATTISGARH/images/LOGO_HD/image.png" group-title="IN | News",News State MP & CHG KBCT
- tvg-name: News State MP & CHG KBCT
- tvg-id: NewsStateMPCHG.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS_STATE_MADHYA_PRADESH_CHHATTISGARH/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://jmp2.uk/stvp-IN4000012ML
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## News State Punjab Haryana Himachal KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsStatePunjabHaryanaHimachal.in@SD" tvg-name="News State Punjab Haryana Himachal KBCT" tvg-logo="" group-title="IN | News",News State Punjab Haryana Himachal KBCT
- tvg-name: News State Punjab Haryana Himachal KBCT
- tvg-id: NewsStatePunjabHaryanaHimachal.in@SD
- Logo: not set
- Group: IN | News
- Stream: https://jmp2.uk/stvp-IN300083R1
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## News State UP & UK KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsStateUPUK.in@SD" tvg-name="News State UP & UK KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS_STATE_UP_UK/images/LOGO_HD/image.png" group-title="IN | News",News State UP & UK KBCT
- tvg-name: News State UP & UK KBCT
- tvg-id: NewsStateUPUK.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS_STATE_UP_UK/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://jmp2.uk/stvp-IN3000846P
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## News Tamil 24x7 KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsTamil24x7.in@SD" tvg-name="News Tamil 24x7 KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS_TAMIL_24X7/images/LOGO_HD/image.png" group-title="IN | News",News Tamil 24x7 KBCT
- tvg-name: News Tamil 24x7 KBCT
- tvg-id: NewsTamil24x7.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NEWS_TAMIL_24X7/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/newstamil/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.357s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News TV India KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsTVIndia.in@SD" tvg-name="News TV India KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/News_TV_India.png" group-title="IN | News",News TV India KBCT
- tvg-name: News TV India KBCT
- tvg-id: NewsTVIndia.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/News_TV_India.png
- Group: IN | News
- Stream: https://streamlive.livebox.co.in/NewsTVIndiahls/live.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.427s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## News9Live KBCT
- EXTINF: #EXTINF:-1 tvg-id="News9Live.in@SD" tvg-name="News9Live KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/News9.png" group-title="IN | News",News9Live KBCT
- tvg-name: News9Live KBCT
- tvg-id: News9Live.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/News9.png
- Group: IN | News
- Stream: https://amg01106-amg01106c3-amgplt0747.playout.now3.amagi.tv/amg01106c3/hls.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.072s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NewsX KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsX.in@SD" tvg-name="NewsX KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143624_ld_h15_aa.png?lock=720x540" group-title="IN | News",NewsX KBCT
- tvg-name: NewsX KBCT
- tvg-id: NewsX.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143624_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/1765/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.702s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NewsX World KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewsXWorld.in@HD" tvg-name="NewsX World KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/News_X_World.png" group-title="IN | News",NewsX World KBCT
- tvg-name: NewsX World KBCT
- tvg-id: NewsXWorld.in@HD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/News_X_World.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/1049/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.084s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NK TV 24x7 KBCT
- EXTINF: #EXTINF:-1 tvg-id="NKTV24x7.in@SD" tvg-name="NK TV 24x7 KBCT" tvg-logo="https://www.nktv.in/wp-content/uploads/2023/01/NEW-LOGO-NEW.png" group-title="IN | News",NK TV 24x7 KBCT
- tvg-name: NK TV 24x7 KBCT
- tvg-id: NKTV24x7.in@SD
- Logo: https://www.nktv.in/wp-content/uploads/2023/01/NEW-LOGO-NEW.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/nktv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.085s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NK TV Bangla KBCT
- EXTINF: #EXTINF:-1 tvg-id="NKTVBangla.in@SD" tvg-name="NK TV Bangla KBCT" tvg-logo="https://www.nktvbangla.com/wp-content/uploads/2023/09/WhatsApp-Image-2023-09-12-at-2.59.18-PM.jpg" group-title="IN | News",NK TV Bangla KBCT
- tvg-name: NK TV Bangla KBCT
- tvg-id: NKTVBangla.in@SD
- Logo: https://www.nktvbangla.com/wp-content/uploads/2023/09/WhatsApp-Image-2023-09-12-at-2.59.18-PM.jpg
- Group: IN | News
- Stream: https://mumt05.tangotv.in/87NeALx2NKTVPLUSBANGLA/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.841s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Northeast Live KBCT
- EXTINF: #EXTINF:-1 tvg-id="NortheastLive.in@HD" tvg-name="Northeast Live KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NORTH_EAST_LIVE/images/LOGO_HD/image.png" group-title="IN | News",Northeast Live KBCT
- tvg-name: Northeast Live KBCT
- tvg-id: NortheastLive.in@HD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_NORTH_EAST_LIVE/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://server.thelegitpro.in/northeastlive/northeastlive/index.fmp4.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.617s
- Probe results: hls_manifest_child_and_segment_pass, http_404, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NSC9 News KBCT
- EXTINF: #EXTINF:-1 tvg-id="NSC9News.in@SD" tvg-name="NSC9 News KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/nsc9.png" group-title="IN | News",NSC9 News KBCT
- tvg-name: NSC9 News KBCT
- tvg-id: NSC9News.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/nsc9.png
- Group: IN | News
- Stream: https://legitpro.co.in/nsc9/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.631s
- Probe results: http_404, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NTV Telugu KBCT
- EXTINF: #EXTINF:-1 tvg-id="NTVTelugu.in@SD" tvg-name="NTV Telugu KBCT" tvg-logo="https://i.imgur.com/WqTIoWS.png" group-title="IN | News",NTV Telugu KBCT
- tvg-name: NTV Telugu KBCT
- tvg-id: NTVTelugu.in@SD
- Logo: https://i.imgur.com/WqTIoWS.png
- Group: IN | News
- Stream: https://mumbai-edge.smartplaytv.in/NTVTelugu/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.641s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Onkar News KBCT
- EXTINF: #EXTINF:-1 tvg-id="OnkarNews.in@SD" tvg-name="Onkar News KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/onkarnews.png" group-title="IN | News",Onkar News KBCT
- tvg-name: Onkar News KBCT
- tvg-id: OnkarNews.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/onkarnews.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/onkarnews/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.092s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Polimer News KBCT
- EXTINF: #EXTINF:-1 tvg-id="PolimerNews.in@SD" tvg-name="Polimer News KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143664_ld_h9_aa.png?lock=720x540" group-title="IN | News",Polimer News KBCT
- tvg-name: Polimer News KBCT
- tvg-id: PolimerNews.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143664_ld_h9_aa.png?lock=720x540
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/1245/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.826s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Power TV (India) KBCT
- EXTINF: #EXTINF:-1 tvg-id="PowerTV.in@SD" tvg-name="Power TV (India) KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_POWER_TV/images/LOGO_HD/image.png" group-title="IN | News",Power TV (India) KBCT
- tvg-name: Power TV (India) KBCT
- tvg-id: PowerTV.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_POWER_TV/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/247/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.803s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Prag News KBCT
- EXTINF: #EXTINF:-1 tvg-id="PragNews.in@SD" tvg-name="Prag News KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143671_ld_h15_aa.png?lock=720x540" group-title="IN | News",Prag News KBCT
- tvg-name: Prag News KBCT
- tvg-id: PragNews.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143671_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://d1msejlow1t3l4.cloudfront.net/fta/pragnews/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.024s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Prameya News7 KBCT
- EXTINF: #EXTINF:-1 tvg-id="PrameyaNews7.in@SD" tvg-name="Prameya News7 KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143578_ld_h15_aa.png?lock=720x540" group-title="IN | News",Prameya News7 KBCT
- tvg-name: Prameya News7 KBCT
- tvg-id: PrameyaNews7.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143578_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/7c8ab820-a4ad-4c48-b326-2d7bc6639cef/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.354s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Pratham Khabar 24x7 KBCT
- EXTINF: #EXTINF:-1 tvg-id="PrathamKhabar24x7.in@SD" tvg-name="Pratham Khabar 24x7 KBCT" tvg-logo="https://i.imgur.com/HNsg5Px.png" group-title="IN | News",Pratham Khabar 24x7 KBCT
- tvg-name: Pratham Khabar 24x7 KBCT
- tvg-id: PrathamKhabar24x7.in@SD
- Logo: https://i.imgur.com/HNsg5Px.png
- Group: IN | News
- Stream: https://livelegitpro.in/hls2/newstime/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.599s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Pratidin Time KBCT
- EXTINF: #EXTINF:-1 tvg-id="PratidinTime.in@SD" tvg-name="Pratidin Time KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PRATIDIN_TIME/images/LOGO_HD/image.png" group-title="IN | News",Pratidin Time KBCT
- tvg-name: Pratidin Time KBCT
- tvg-id: PratidinTime.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PRATIDIN_TIME/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/1437/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.833s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Prime News KBCT
- EXTINF: #EXTINF:-1 tvg-id="PrimeNews.in@SD" tvg-name="Prime News KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Prime_News.png" group-title="IN | News",Prime News KBCT
- tvg-name: Prime News KBCT
- tvg-id: PrimeNews.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Prime_News.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/primenews/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.093s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Prime9 News KBCT
- EXTINF: #EXTINF:-1 tvg-id="Prime9News.in@SD" tvg-name="Prime9 News KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Prime_9_News.png" group-title="IN | News",Prime9 News KBCT
- tvg-name: Prime9 News KBCT
- tvg-id: Prime9News.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Prime_9_News.png
- Group: IN | News
- Stream: https://mumbai-edge.smartplaytv.in/Prime9News/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.767s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## PTC News KBCT
- EXTINF: #EXTINF:-1 tvg-id="PTCNews.in@SD" tvg-name="PTC News KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PTC_NEWS/images/LOGO_HD/image.png" group-title="IN | News",PTC News KBCT
- tvg-name: PTC News KBCT
- tvg-id: PTCNews.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PTC_NEWS/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/182/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.808s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Public First KBCT
- EXTINF: #EXTINF:-1 tvg-id="PublicFirst.in@SD" tvg-name="Public First KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Public_First.png" group-title="IN | News",Public First KBCT
- tvg-name: Public First KBCT
- tvg-id: PublicFirst.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Public_First.png
- Group: IN | News
- Stream: http://103.175.73.12:8080/live/237/237_0.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.498s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Public TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="PublicTV.in@SD" tvg-name="Public TV KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PUBLIC_TV/images/LOGO_HD/image.png" group-title="IN | News",Public TV KBCT
- tvg-name: Public TV KBCT
- tvg-id: PublicTV.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PUBLIC_TV/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/439/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.729s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Pudhari News KBCT
- EXTINF: #EXTINF:-1 tvg-id="PudhariNews.in@SD" tvg-name="Pudhari News KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PUDHARI_NEWS/images/LOGO_HD/image.png" group-title="IN | News",Pudhari News KBCT
- tvg-name: Pudhari News KBCT
- tvg-id: PudhariNews.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PUDHARI_NEWS/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://streams.tangotv.in/PUDHARINEWS/ORIGIN/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.801s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Pulse 24 KBCT
- EXTINF: #EXTINF:-1 tvg-id="Pulse24.in@SD" tvg-name="Pulse 24 KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Pulse_24.png" group-title="IN | News",Pulse 24 KBCT
- tvg-name: Pulse 24 KBCT
- tvg-id: Pulse24.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Pulse_24.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/pulse24news/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.098s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Puthiya Thalaimurai KBCT
- EXTINF: #EXTINF:-1 tvg-id="PuthiyaThalaimurai.in@SD" tvg-name="Puthiya Thalaimurai KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143692_ld_h15_aa.png?lock=720x540" group-title="IN | News",Puthiya Thalaimurai KBCT
- tvg-name: Puthiya Thalaimurai KBCT
- tvg-id: PuthiyaThalaimurai.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143692_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/1261/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.145s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Puthiya Thalaimurai Express KBCT
- EXTINF: #EXTINF:-1 tvg-id="PuthiyaThalaimuraiExpress.in@SD" tvg-name="Puthiya Thalaimurai Express KBCT" tvg-logo="https://www.lyngsat.com/logo/tv/pp/puthiya-thalaimurai-express-in.png" group-title="IN | News",Puthiya Thalaimurai Express KBCT
- tvg-name: Puthiya Thalaimurai Express KBCT
- tvg-id: PuthiyaThalaimuraiExpress.in@SD
- Logo: https://www.lyngsat.com/logo/tv/pp/puthiya-thalaimurai-express-in.png
- Group: IN | News
- Stream: https://samitaorigin.tangotv.in/PUTHIYAEXPRESS/SAMITAORIGIN/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.822s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Raatdin Bangla KBCT
- EXTINF: #EXTINF:-1 tvg-id="RaatdinBangla.in@SD" tvg-name="Raatdin Bangla KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/raatdinbangla.png" group-title="IN | News",Raatdin Bangla KBCT
- tvg-name: Raatdin Bangla KBCT
- tvg-id: RaatdinBangla.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/raatdinbangla.png
- Group: IN | News
- Stream: https://server.playontv.in/raatdinbangla/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.644s
- Probe results: http_404, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Raj News Kannada KBCT
- EXTINF: #EXTINF:-1 tvg-id="RajNewsKannada.in@SD" tvg-name="Raj News Kannada KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_RAJ_NEWS_KANNADA/images/LOGO_HD/image.png" group-title="IN | News",Raj News Kannada KBCT
- tvg-name: Raj News Kannada KBCT
- tvg-id: RajNewsKannada.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_RAJ_NEWS_KANNADA/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/1507/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.681s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Raj News Malayalam KBCT
- EXTINF: #EXTINF:-1 tvg-id="RajNewsMalayalam.in@SD" tvg-name="Raj News Malayalam KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_RAJ_NEWS_MALAYALAM/images/LOGO_HD/image.png" group-title="IN | News",Raj News Malayalam KBCT
- tvg-name: Raj News Malayalam KBCT
- tvg-id: RajNewsMalayalam.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_RAJ_NEWS_MALAYALAM/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://mumt04.tangotv.in/m18aqlK4RAJNEWSMALAYALAM/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.863s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Raj News Telugu KBCT
- EXTINF: #EXTINF:-1 tvg-id="RajNewsTelugu.in@SD" tvg-name="Raj News Telugu KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_RAJ_NEWS_TELUGU/images/LOGO_HD/image.png" group-title="IN | News",Raj News Telugu KBCT
- tvg-name: Raj News Telugu KBCT
- tvg-id: RajNewsTelugu.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_RAJ_NEWS_TELUGU/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/279/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.705s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Real News Kerala KBCT
- EXTINF: #EXTINF:-1 tvg-id="RealNewsKerala.in@SD" tvg-name="Real News Kerala KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Real_News_Kerala.png" group-title="IN | News",Real News Kerala KBCT
- tvg-name: Real News Kerala KBCT
- tvg-id: RealNewsKerala.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Real_News_Kerala.png
- Group: IN | News
- Stream: https://bk7l298nyx53-hls-live.5centscdn.com/realnews/e7dee419f91aa9e65939d3677fb9c4f5.sdp/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.088s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Reporter TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="ReporterTV.in@SD" tvg-name="Reporter TV KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s85096_ld_h15_aa.png?lock=720x540" group-title="IN | News",Reporter TV KBCT
- tvg-name: Reporter TV KBCT
- tvg-id: ReporterTV.in@SD
- Logo: https://dtil.tmsimg.com/assets/s85096_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/1510/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.696s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Rozana Spokesman KBCT
- EXTINF: #EXTINF:-1 tvg-id="RozanaSpokesman.in@SD" tvg-name="Rozana Spokesman KBCT" tvg-logo="https://www.rozanaspokesman.in/images/logospokesman.png" group-title="IN | News",Rozana Spokesman KBCT
- tvg-name: Rozana Spokesman KBCT
- tvg-id: RozanaSpokesman.in@SD
- Logo: https://www.rozanaspokesman.in/images/logospokesman.png
- Group: IN | News
- Stream: https://live1.ottlive.co.in/spokesman/spokesman/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.539s
- Probe results: http_404, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## RT India KBCT
- EXTINF: #EXTINF:-1 tvg-id="RTIndia.in@HD" tvg-name="RT India KBCT" tvg-logo="https://upload.wikimedia.org/wikipedia/commons/a/a0/Russia-today-logo.svg" group-title="IN | News",RT India KBCT
- tvg-name: RT India KBCT
- tvg-id: RTIndia.in@HD
- Logo: https://upload.wikimedia.org/wikipedia/commons/a/a0/Russia-today-logo.svg
- Group: IN | News
- Stream: https://mumbai-edge.smartplaytv.in/RTIndia/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.828s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sach Bedhadak KBCT
- EXTINF: #EXTINF:-1 tvg-id="SachBedhadak.in@SD" tvg-name="Sach Bedhadak KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s158864_ld_h15_aa.png?lock=720x540" group-title="IN | News",Sach Bedhadak KBCT
- tvg-name: Sach Bedhadak KBCT
- tvg-id: SachBedhadak.in@SD
- Logo: https://dtil.tmsimg.com/assets/s158864_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://sbnews.nexcdn.online/sbnews/live/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.751s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sadhna News Madhya Pradesh/Chhattisgarh KBCT
- EXTINF: #EXTINF:-1 tvg-id="SadhnaNewsMadhyaPradeshChhattisgarh.in@SD" tvg-name="Sadhna News Madhya Pradesh/Chhattisgarh KBCT" tvg-logo="https://i.imgur.com/799WMit.png" group-title="IN | News",Sadhna News Madhya Pradesh/Chhattisgarh KBCT
- tvg-name: Sadhna News Madhya Pradesh/Chhattisgarh KBCT
- tvg-id: SadhnaNewsMadhyaPradeshChhattisgarh.in@SD
- Logo: https://i.imgur.com/799WMit.png
- Group: IN | News
- Stream: https://mumt04.tangotv.in/m18aqlK4SADHNEWSPMRAJ/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.816s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sakshi TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="SakshiTV.in@SD" tvg-name="Sakshi TV KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_SAKSHI_TV/images/LOGO_HD/image.png" group-title="IN | News",Sakshi TV KBCT
- tvg-name: Sakshi TV KBCT
- tvg-id: SakshiTV.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_SAKSHI_TV/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/sakshitv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.486s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Salaam TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="SalaamTV.in@SD" tvg-name="Salaam TV KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s144466_ld_h15_aa.png?lock=720x540" group-title="IN | News",Salaam TV KBCT
- tvg-name: Salaam TV KBCT
- tvg-id: SalaamTV.in@SD
- Logo: https://dtil.tmsimg.com/assets/s144466_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://d2o3r1shda7xvv.cloudfront.net/index_5.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.126s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Samachar Plus 24x7 KBCT
- EXTINF: #EXTINF:-1 tvg-id="SamacharPlus24x7.in@SD" tvg-name="Samachar Plus 24x7 KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Samachar_Plus.png" group-title="IN | News",Samachar Plus 24x7 KBCT
- tvg-name: Samachar Plus 24x7 KBCT
- tvg-id: SamacharPlus24x7.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Samachar_Plus.png
- Group: IN | News
- Stream: https://fta.ektv.in/live/589/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.725s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sandesh News KBCT
- EXTINF: #EXTINF:-1 tvg-id="SandeshNews.in@SD" tvg-name="Sandesh News KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143755_ld_h15_aa.png?lock=720x540" group-title="IN | News",Sandesh News KBCT
- tvg-name: Sandesh News KBCT
- tvg-id: SandeshNews.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143755_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://stream.ottlive.co.in/sandeshnews/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.093s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sanjha TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="SanjhaTV.in@SD" tvg-name="Sanjha TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/shows/epgdata/fb64ab576dd7ed93942eaf11c3282afc.jpg" group-title="IN | News",Sanjha TV KBCT
- tvg-name: Sanjha TV KBCT
- tvg-id: SanjhaTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/shows/epgdata/fb64ab576dd7ed93942eaf11c3282afc.jpg
- Group: IN | News
- Stream: https://livestream.unlimitedcdn.com/sanjhatv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.461s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sansad TV 1 HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="SansadTV1.in@HD" tvg-name="Sansad TV 1 HD KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_SANSAD_TV_SYMHYP_1_HD/images/LOGO_HD/LOGO_HD_image.png" group-title="IN | News",Sansad TV 1 HD KBCT
- tvg-name: Sansad TV 1 HD KBCT
- tvg-id: SansadTV1.in@HD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_SANSAD_TV_SYMHYP_1_HD/images/LOGO_HD/LOGO_HD_image.png
- Group: IN | News
- Stream: https://d2lk5u59tns74c.cloudfront.net/out/v1/fff8f20221d5456e8922e689d71dedc3/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.195s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sansad TV 2 HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="SansadTV2.in@HD" tvg-name="Sansad TV 2 HD KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143761_ld_h15_aa.png?lock=720x540" group-title="IN | News",Sansad TV 2 HD KBCT
- tvg-name: Sansad TV 2 HD KBCT
- tvg-id: SansadTV2.in@HD
- Logo: https://dtil.tmsimg.com/assets/s143761_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://d2lk5u59tns74c.cloudfront.net/out/v1/e4182054dce340da9e0ff38b6b3658a4/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.168s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## STV Haryana News KBCT
- EXTINF: #EXTINF:-1 tvg-id="STVHaryanaNews.in@SD" tvg-name="STV Haryana News KBCT" tvg-logo="https://i.imgur.com/TJRZo9e.png" group-title="IN | News",STV Haryana News KBCT
- tvg-name: STV Haryana News KBCT
- tvg-id: STVHaryanaNews.in@SD
- Logo: https://i.imgur.com/TJRZo9e.png
- Group: IN | News
- Stream: http://103.175.73.12:8080/live/607/607_0.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.492s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sudarshan News KBCT
- EXTINF: #EXTINF:-1 tvg-id="SudarshanNews.in@SD" tvg-name="Sudarshan News KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_SUDARSHAN_NEWS/images/LOGO_HD/image.png" group-title="IN | News",Sudarshan News KBCT
- tvg-name: Sudarshan News KBCT
- tvg-id: SudarshanNews.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_SUDARSHAN_NEWS/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://ott.livelegitpro.in/sudarshannews/sudarshannews/tracks-v1/index.fmp4.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.796s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Surya Samachar KBCT
- EXTINF: #EXTINF:-1 tvg-id="SuryaSamachar.in@SD" tvg-name="Surya Samachar KBCT" tvg-logo="https://i.imgur.com/vxs1kRB.png" group-title="IN | News",Surya Samachar KBCT
- tvg-name: Surya Samachar KBCT
- tvg-id: SuryaSamachar.in@SD
- Logo: https://i.imgur.com/vxs1kRB.png
- Group: IN | News
- Stream: https://d1msejlow1t3l4.cloudfront.net/fta/suryasamachar/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.027s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Suvarna News SD KBCT
- EXTINF: #EXTINF:-1 tvg-id="SuvarnaNews.in@SD" tvg-name="Suvarna News SD KBCT" tvg-logo="https://i.imgur.com/0H1HObK.png" group-title="IN | News",Suvarna News SD KBCT
- tvg-name: Suvarna News SD KBCT
- tvg-id: SuvarnaNews.in@SD
- Logo: https://i.imgur.com/0H1HObK.png
- Group: IN | News
- Stream: https://streams.tangotv.in/SUVARNANEWS/ORIGIN/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.825s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Swadesh News KBCT
- EXTINF: #EXTINF:-1 tvg-id="SwadeshNews.in@SD" tvg-name="Swadesh News KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Swadesh_News.png" group-title="IN | News",Swadesh News KBCT
- tvg-name: Swadesh News KBCT
- tvg-id: SwadeshNews.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Swadesh_News.png
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/465/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.761s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Swaraj Express SMBC KBCT
- EXTINF: #EXTINF:-1 tvg-id="SwarajExpressSMBC.in@SD" tvg-name="Swaraj Express SMBC KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/SMBC_TV.png" group-title="IN | News",Swaraj Express SMBC KBCT
- tvg-name: Swaraj Express SMBC KBCT
- tvg-id: SwarajExpressSMBC.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/SMBC_TV.png
- Group: IN | News
- Stream: https://d1msejlow1t3l4.cloudfront.net/fta/swarajexpresssmbc/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.025s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## T News KBCT
- EXTINF: #EXTINF:-1 tvg-id="TNews.in@SD" tvg-name="T News KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143919_ld_h15_aa.png?lock=720x540" group-title="IN | News",T News KBCT
- tvg-name: T News KBCT
- tvg-id: TNews.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143919_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://cdn.pishow.tv/ott/live/385/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.666s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Tara TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="TaraTV.in@SD" tvg-name="Tara TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Tara_TV.png" group-title="IN | News",Tara TV KBCT
- tvg-name: Tara TV KBCT
- tvg-id: TaraTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Tara_TV.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/taratv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.481s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## The Bonus KBCT
- EXTINF: #EXTINF:-1 tvg-id="TheBonus.in@SD" tvg-name="The Bonus KBCT" tvg-logo="https://cdn.neotvapp.com/file/quickfox/top-tv/channels/bonus-1792417058870.jpg" group-title="IN | News",The Bonus KBCT
- tvg-name: The Bonus KBCT
- tvg-id: TheBonus.in@SD
- Logo: https://cdn.neotvapp.com/file/quickfox/top-tv/channels/bonus-1792417058870.jpg
- Group: IN | News
- Stream: https://stream.ottlive.co.in/thebonus/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.433s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## The Unmute KBCT
- EXTINF: #EXTINF:-1 tvg-id="TheUnmute.in@SD" tvg-name="The Unmute KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/unmute.png" group-title="IN | News",The Unmute KBCT
- tvg-name: The Unmute KBCT
- tvg-id: TheUnmute.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/unmute.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/unmute/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.487s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## The Voice TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="TheVoiceTV.in@SD" tvg-name="The Voice TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/thevoicetv.png" group-title="IN | News",The Voice TV KBCT
- tvg-name: The Voice TV KBCT
- tvg-id: TheVoiceTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/thevoicetv.png
- Group: IN | News
- Stream: https://legitpro.co.in/thevoicetv/thevoicetv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.94s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Times Now Navbharat KBCT
- EXTINF: #EXTINF:-1 tvg-id="TimesNowNavbharat.in@SD" tvg-name="Times Now Navbharat KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TIMES_NOW_NAVBHARAT_HD/images/LOGO_HD/image.png" group-title="IN | News",Times Now Navbharat KBCT
- tvg-name: Times Now Navbharat KBCT
- tvg-id: TimesNowNavbharat.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_TIMES_NOW_NAVBHARAT_HD/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/a5ee7c4e7a2a4b15a22a3bcf523b9776/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.115s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TNP News KBCT
- EXTINF: #EXTINF:-1 tvg-id="TNPNews.in@SD" tvg-name="TNP News KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/TNP_News.png" group-title="IN | News",TNP News KBCT
- tvg-name: TNP News KBCT
- tvg-id: TNPNews.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/TNP_News.png
- Group: IN | News
- Stream: https://server.thelegitpro.in/tnpnews/tnpnews/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.903s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## TOI Global KBCT
- EXTINF: #EXTINF:-1 tvg-id="TOIGlobal.in@SD" tvg-name="TOI Global KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/npnhm84gz9.png" group-title="IN | News",TOI Global KBCT
- tvg-name: TOI Global KBCT
- tvg-id: TOIGlobal.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/npnhm84gz9.png
- Group: IN | News
- Stream: https://live.sli.ke/live/npnhm84gz9/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.507s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Top News Marathi KBCT
- EXTINF: #EXTINF:-1 tvg-id="TopNewsMarathi.in@SD" tvg-name="Top News Marathi KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/topnewsmarathi.png" group-title="IN | News",Top News Marathi KBCT
- tvg-name: Top News Marathi KBCT
- tvg-id: TopNewsMarathi.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/topnewsmarathi.png
- Group: IN | News
- Stream: https://live1.ottlive.co.in/topnewsmarathi/topnewsmarathi/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.857s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## UP NOW KBCT
- EXTINF: #EXTINF:-1 tvg-id="UPNOW.in@SD" tvg-name="UP NOW KBCT" tvg-logo="https://papaji.freetvindia.com/media/channels/Upnow.png" group-title="IN | News",UP NOW KBCT
- tvg-name: UP NOW KBCT
- tvg-id: UPNOW.in@SD
- Logo: https://papaji.freetvindia.com/media/channels/Upnow.png
- Group: IN | News
- Stream: http://45.122.122.61:8080/UPNOW/video.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.512s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## V6 News KBCT
- EXTINF: #EXTINF:-1 tvg-id="V6News.in@SD" tvg-name="V6 News KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s144047_ld_h15_aa.png?lock=720x540" group-title="IN | News",V6 News KBCT
- tvg-name: V6 News KBCT
- tvg-id: V6News.in@SD
- Logo: https://dtil.tmsimg.com/assets/s144047_ld_h15_aa.png?lock=720x540
- Group: IN | News
- Stream: https://d1rc86nwwc9fag.cloudfront.net/140622/v6newsdev/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b
- Tier: STRONG (3/3 passed)
- Average latency: 0.076s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Vande Bharat News KBCT
- EXTINF: #EXTINF:-1 tvg-id="VandeBharatNews.in@SD" tvg-name="Vande Bharat News KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Vande_Bharat.png" group-title="IN | News",Vande Bharat News KBCT
- tvg-name: Vande Bharat News KBCT
- tvg-id: VandeBharatNews.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Vande_Bharat.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/vandebharatnews/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.473s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## VBC News KBCT
- EXTINF: #EXTINF:-1 tvg-id="VBCNews.in@SD" tvg-name="VBC News KBCT" tvg-logo="https://i.imgur.com/SvXCjha.png" group-title="IN | News",VBC News KBCT
- tvg-name: VBC News KBCT
- tvg-id: VBCNews.in@SD
- Logo: https://i.imgur.com/SvXCjha.png
- Group: IN | News
- Stream: https://live.skystream.in/live/vbcthdpza/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.319s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Velicham TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="VelichamTV.in@SD" tvg-name="Velicham TV KBCT" tvg-logo="https://upload.wikimedia.org/wikipedia/en/e/e4/Logo_of_Velicham_TV.png" group-title="IN | News",Velicham TV KBCT
- tvg-name: Velicham TV KBCT
- tvg-id: VelichamTV.in@SD
- Logo: https://upload.wikimedia.org/wikipedia/en/e/e4/Logo_of_Velicham_TV.png
- Group: IN | News
- Stream: https://mumbai-edge.smartplaytv.in/Velichamtv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.781s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Vistaar News KBCT
- EXTINF: #EXTINF:-1 tvg-id="VistaarNews.in@SD" tvg-name="Vistaar News KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_VISTAAR_NEWS/images/LOGO_HD/image.png" group-title="IN | News",Vistaar News KBCT
- tvg-name: Vistaar News KBCT
- tvg-id: VistaarNews.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_VISTAAR_NEWS/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://stream.ottlive.co.in/vistaartv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.365s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## VTV News KBCT
- EXTINF: #EXTINF:-1 tvg-id="VTVNews.in@SD" tvg-name="VTV News KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_VTV_GUJARATI/images/LOGO_HD/image.png" group-title="IN | News",VTV News KBCT
- tvg-name: VTV News KBCT
- tvg-id: VTVNews.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_VTV_GUJARATI/images/LOGO_HD/image.png
- Group: IN | News
- Stream: https://d2lk5u59tns74c.cloudfront.net/out/v1/bbbd0954bad143e783c4bd3ab6ed05bc/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.178s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## WeatherSpy (India) KBCT
- EXTINF: #EXTINF:-1 tvg-id="WeatherSpy.in@SD" tvg-name="WeatherSpy (India) KBCT" tvg-logo="https://i.imgur.com/KIEKOt1.png" group-title="IN | News",WeatherSpy (India) KBCT
- tvg-name: WeatherSpy (India) KBCT
- tvg-id: WeatherSpy.in@SD
- Logo: https://i.imgur.com/KIEKOt1.png
- Group: IN | News
- Stream: https://jukin-weatherspy-2-in.samsung.wurl.tv/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.052s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## WION KBCT
- EXTINF: #EXTINF:-1 tvg-id="WION.in@SD" tvg-name="WION KBCT" tvg-logo="https://i.imgur.com/Wc5Z3iS.png" group-title="IN | News",WION KBCT
- tvg-name: WION KBCT
- tvg-id: WION.in@SD
- Logo: https://i.imgur.com/Wc5Z3iS.png
- Group: IN | News
- Stream: http://vg-zeefta.akamaized.net/ptnr-yupptv/title-wion/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/20c3c0d9-0256-43fe-bca6-70fdd490b957/main.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.325s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## World Punjabi TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="WorldPunjabiTV.in@SD" tvg-name="World Punjabi TV KBCT" tvg-logo="https://papaji.freetvindia.com/media/World_Punjabi_TV.png" group-title="IN | News",World Punjabi TV KBCT
- tvg-name: World Punjabi TV KBCT
- tvg-id: WorldPunjabiTV.in@SD
- Logo: https://papaji.freetvindia.com/media/World_Punjabi_TV.png
- Group: IN | News
- Stream: https://live1.ottlive.co.in/worldpunjabitv/worldpunjabitv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.807s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee 24 Ghanta KBCT
- EXTINF: #EXTINF:-1 tvg-id="Zee24Ghanta.in@SD" tvg-name="Zee 24 Ghanta KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG0022KGXP.png?lock=720x540" group-title="IN | News",Zee 24 Ghanta KBCT
- tvg-name: Zee 24 Ghanta KBCT
- tvg-id: Zee24Ghanta.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG0022KGXP.png?lock=720x540
- Group: IN | News
- Stream: https://d2dsoyvkr33m05.cloudfront.net/index_4.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.259s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee 24 Kalak KBCT
- EXTINF: #EXTINF:-1 tvg-id="Zee24Kalak.in@SD" tvg-name="Zee 24 Kalak KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG00230P1R.png?lock=720x540" group-title="IN | News",Zee 24 Kalak KBCT
- tvg-name: Zee 24 Kalak KBCT
- tvg-id: Zee24Kalak.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG00230P1R.png?lock=720x540
- Group: IN | News
- Stream: https://vg-zeefta.akamaized.net/ptnr-yupptv/title-zee24kalak/v1/manifest/611d79b11b77e2f571934fd80ca1413453772ac7/497f7199-758d-495d-9d2f-a5489231c428/14b7c8ec-16da-47f2-8d7e-5bbaec67b3e2/3.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.308s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee 24 Taas KBCT
- EXTINF: #EXTINF:-1 tvg-id="Zee24Taas.in@SD" tvg-name="Zee 24 Taas KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG00230LKE.png?lock=720x540" group-title="IN | News",Zee 24 Taas KBCT
- tvg-name: Zee 24 Taas KBCT
- tvg-id: Zee24Taas.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG00230LKE.png?lock=720x540
- Group: IN | News
- Stream: https://dgrvlduwztkd4.cloudfront.net/index_5.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.135s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee Bharat KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZeeBharat.in@SD" tvg-name="Zee Bharat KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG00230QBL.png?lock=720x540" group-title="IN | News",Zee Bharat KBCT
- tvg-name: Zee Bharat KBCT
- tvg-id: ZeeBharat.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG00230QBL.png?lock=720x540
- Group: IN | News
- Stream: https://vg-zeefta.akamaized.net/ptnr-yupptv/title-zeehindustan/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/96bbab12-582e-4540-af70-510ab6824581/main.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.502s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee Bihar Jharkhand KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZeeBiharJharkhand.in@SD" tvg-name="Zee Bihar Jharkhand KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG00230Y44.png?lock=720x540" group-title="IN | News",Zee Bihar Jharkhand KBCT
- tvg-name: Zee Bihar Jharkhand KBCT
- tvg-id: ZeeBiharJharkhand.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG00230Y44.png?lock=720x540
- Group: IN | News
- Stream: https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/in/YuppTV/ZeeBiharJharkhand.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.053s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee Business KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZeeBusiness.in@SD" tvg-name="Zee Business KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG00230YYJ.png?lock=720x540" group-title="IN | News",Zee Business KBCT
- tvg-name: Zee Business KBCT
- tvg-id: ZeeBusiness.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG00230YYJ.png?lock=720x540
- Group: IN | News
- Stream: https://vg-zeefta.akamaized.net/ptnr-yupptv/title-zee_business/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/af1b3fa3-f56d-4741-9c63-78409a798988/main.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.346s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee Delhi NCR Haryana KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZeeDelhiNCRHaryana.in@SD" tvg-name="Zee Delhi NCR Haryana KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG0023166M.png?lock=720x540" group-title="IN | News",Zee Delhi NCR Haryana KBCT
- tvg-name: Zee Delhi NCR Haryana KBCT
- tvg-id: ZeeDelhiNCRHaryana.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG0023166M.png?lock=720x540
- Group: IN | News
- Stream: https://vg-zeefta.akamaized.net/ptnr-yupptv/title-zeedelhincr/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/cc483a15-1b39-4642-872d-5d08d362ed01/main.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.372s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee Kannada News KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZeeKannadaNews.in@SD" tvg-name="Zee Kannada News KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Zee_Kannada_News.png" group-title="IN | News",Zee Kannada News KBCT
- tvg-name: Zee Kannada News KBCT
- tvg-id: ZeeKannadaNews.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Zee_Kannada_News.png
- Group: IN | News
- Stream: https://d3vzwoqcbpfm8p.cloudfront.net/index_4.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.506s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee Madhya Pradesh Chhattisgarh KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZeeMadhyaPradeshChhattisgarh.in@SD" tvg-name="Zee Madhya Pradesh Chhattisgarh KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG002316X5.png?lock=720x540" group-title="IN | News",Zee Madhya Pradesh Chhattisgarh KBCT
- tvg-name: Zee Madhya Pradesh Chhattisgarh KBCT
- tvg-id: ZeeMadhyaPradeshChhattisgarh.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG002316X5.png?lock=720x540
- Group: IN | News
- Stream: https://vg-zeefta.akamaized.net/ptnr-yupptv/title-zeemadhyachhattisgarh/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/2ab17056-6187-4f0e-a34d-f436ac479d6c/main.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.475s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee Punjab Haryana Himachal KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZeePunjabHaryanaHimachal.in@SD" tvg-name="Zee Punjab Haryana Himachal KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG0022KHKS.png?lock=720x540" group-title="IN | News",Zee Punjab Haryana Himachal KBCT
- tvg-name: Zee Punjab Haryana Himachal KBCT
- tvg-id: ZeePunjabHaryanaHimachal.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG0022KHKS.png?lock=720x540
- Group: IN | News
- Stream: https://vg-zeefta.akamaized.net/ptnr-yupptv/title-zeepunjabharyanahima/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/65eed269-2f3a-4dd0-ac89-d18959af28e3/main.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.645s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee Rajasthan KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZeeRajasthan.in@SD" tvg-name="Zee Rajasthan KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG00231732.png?lock=720x540" group-title="IN | News",Zee Rajasthan KBCT
- tvg-name: Zee Rajasthan KBCT
- tvg-id: ZeeRajasthan.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG00231732.png?lock=720x540
- Group: IN | News
- Stream: https://vg-zeefta.akamaized.net/ptnr-yupptv/title-zeerajashthannews/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/8e864b9a-1681-41a0-99a6-387490bc5b24/main.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.503s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee Telugu News KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZeeTeluguNews.in@SD" tvg-name="Zee Telugu News KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG0023178R.png?lock=720x540" group-title="IN | News",Zee Telugu News KBCT
- tvg-name: Zee Telugu News KBCT
- tvg-id: ZeeTeluguNews.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG0023178R.png?lock=720x540
- Group: IN | News
- Stream: https://d116gfrn8orazi.cloudfront.net/index.m3u8?akes=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJleHAiOjE3NjcxOTc5NzJ9.O4qmdMPbHwKrCg6hFXvD70vjSPWKQd0a7NrjmFdeMB8
- Tier: STRONG (3/3 passed)
- Average latency: 0.315s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee Uttar Pradesh/Uttarakhand KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZeeUttarPradeshUttarakhand.in@SD" tvg-name="Zee Uttar Pradesh/Uttarakhand KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG002317GQ.png?lock=720x540" group-title="IN | News",Zee Uttar Pradesh/Uttarakhand KBCT
- tvg-name: Zee Uttar Pradesh/Uttarakhand KBCT
- tvg-id: ZeeUttarPradeshUttarakhand.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG002317GQ.png?lock=720x540
- Group: IN | News
- Stream: https://duw35ict5q7th.cloudfront.net/index_3.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.126s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Colors KBCT
- EXTINF: #EXTINF:-1 tvg-id="Colors.in@SD" tvg-name="Colors KBCT" tvg-logo="https://i.imgur.com/M8uCJ0D.png" group-title="IN | Entertainment",Colors KBCT
- tvg-name: Colors KBCT
- tvg-id: Colors.in@SD
- Logo: https://i.imgur.com/M8uCJ0D.png
- Group: IN | Entertainment
- Stream: https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/sg/YuppTV/ColorsAPAC.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.043s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Colors Gujarati KBCT
- EXTINF: #EXTINF:-1 tvg-id="ColorsGujarati.in@SD" tvg-name="Colors Gujarati KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_COLORS_GUJARATI/images/LOGO_HD/image.png" group-title="IN | Entertainment",Colors Gujarati KBCT
- tvg-name: Colors Gujarati KBCT
- tvg-id: ColorsGujarati.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_COLORS_GUJARATI/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/in/YuppTV/ColorsGujarati.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.053s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Colors Kannada HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="ColorsKannada.in@HD" tvg-name="Colors Kannada HD KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_COLORS_KANNADA_HD/images/LOGO_HD/image.png" group-title="IN | Entertainment",Colors Kannada HD KBCT
- tvg-name: Colors Kannada HD KBCT
- tvg-id: ColorsKannada.in@HD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_COLORS_KANNADA_HD/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://da86m1sqpm3o0.cloudfront.net/28072023/smil:colorskannadahd1.smil/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.024s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Colors Marathi HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="ColorsMarathi.in@HD" tvg-name="Colors Marathi HD KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_COLORS_MARATHI/images/LOGO_HD/image.png" group-title="IN | Entertainment",Colors Marathi HD KBCT
- tvg-name: Colors Marathi HD KBCT
- tvg-id: ColorsMarathi.in@HD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_COLORS_MARATHI/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://da86m1sqpm3o0.cloudfront.net/28072023/smil:colorsmarathihd.smil/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.024s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Colors MENA HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="ColorsMENA.in@HD" tvg-name="Colors MENA HD KBCT" tvg-logo="https://i.imgur.com/LjNFTdC.png" group-title="IN | Entertainment",Colors MENA HD KBCT
- tvg-name: Colors MENA HD KBCT
- tvg-id: ColorsMENA.in@HD
- Logo: https://i.imgur.com/LjNFTdC.png
- Group: IN | Entertainment
- Stream: https://da86m1sqpm3o0.cloudfront.net/28072023/smil:colorsme.smil/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.025s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Colors Rishtey Americas KBCT
- EXTINF: #EXTINF:-1 tvg-id="ColorsRishteyAmericas.in@SD" tvg-name="Colors Rishtey Americas KBCT" tvg-logo="https://i.imgur.com/xkOunuW.png" group-title="IN | Entertainment",Colors Rishtey Americas KBCT
- tvg-name: Colors Rishtey Americas KBCT
- tvg-id: ColorsRishteyAmericas.in@SD
- Logo: https://i.imgur.com/xkOunuW.png
- Group: IN | Entertainment
- Stream: https://manatv.akamaized.net/090823/smil:ristheyamerica.smil/playlist.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.074s
- Probe results: hls_manifest_child_and_segment_pass, InvalidURL, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Colors Super KBCT
- EXTINF: #EXTINF:-1 tvg-id="ColorsSuper.in@SD" tvg-name="Colors Super KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_COLORS_SUPER/images/LOGO_HD/image.png" group-title="IN | Entertainment",Colors Super KBCT
- tvg-name: Colors Super KBCT
- tvg-id: ColorsSuper.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_COLORS_SUPER/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://d1rc86nwwc9fag.cloudfront.net/260723/smil:colorssuper1.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b
- Tier: STRONG (3/3 passed)
- Average latency: 0.03s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Colors Tamil HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="ColorsTamil.in@HD" tvg-name="Colors Tamil HD KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_COLORS_TAMIL/images/LOGO_HD/image.png" group-title="IN | Entertainment",Colors Tamil HD KBCT
- tvg-name: Colors Tamil HD KBCT
- tvg-id: ColorsTamil.in@HD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_COLORS_TAMIL/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://da86m1sqpm3o0.cloudfront.net/28072023/smil:colorstamilhd11.smil/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.026s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sony Entertainment Television HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="SonyEntertainmentTelevision.in@HD" tvg-name="Sony Entertainment Television HD KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s159096_ld_h15_aa.png?lock=720x540" group-title="IN | Entertainment",Sony Entertainment Television HD KBCT
- tvg-name: Sony Entertainment Television HD KBCT
- tvg-id: SonyEntertainmentTelevision.in@HD
- Logo: https://dtil.tmsimg.com/assets/s159096_ld_h15_aa.png?lock=720x540
- Group: IN | Entertainment
- Stream: http://38.96.178.205/SONYHD/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.026s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Dangal 2 KBCT
- EXTINF: #EXTINF:-1 tvg-id="Dangal2.in@SD" tvg-name="Dangal 2 KBCT" tvg-logo="https://i.imgur.com/BEr1r7L.png" group-title="IN | Entertainment",Dangal 2 KBCT
- tvg-name: Dangal 2 KBCT
- tvg-id: Dangal2.in@SD
- Logo: https://i.imgur.com/BEr1r7L.png
- Group: IN | Entertainment
- Stream: https://live-dangal2.akamaized.net/liveabr/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.074s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Dangal TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="DangalTV.in@SD" tvg-name="Dangal TV KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_DANGAL/images/LOGO_HD/image.png" group-title="IN | Entertainment",Dangal TV KBCT
- tvg-name: Dangal TV KBCT
- tvg-id: DangalTV.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_DANGAL/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://live-dangal.akamaized.net/liveabr/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.055s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Star Jalsha HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="StarJalsha.in@HD" tvg-name="Star Jalsha HD KBCT" tvg-logo="https://i.imgur.com/IlufzR5.png" group-title="IN | Entertainment",Star Jalsha HD KBCT
- tvg-name: Star Jalsha HD KBCT
- tvg-id: StarJalsha.in@HD
- Logo: https://i.imgur.com/IlufzR5.png
- Group: IN | Entertainment
- Stream: https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starjalsha.smil/chunklist_b1928000.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.049s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee Bangla HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZeeBangla.in@HD" tvg-name="Zee Bangla HD KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ZEE_BANGLA/images/LOGO_HD/LOGO_HD_image.png" group-title="IN | Entertainment",Zee Bangla HD KBCT
- tvg-name: Zee Bangla HD KBCT
- tvg-id: ZeeBangla.in@HD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ZEE_BANGLA/images/LOGO_HD/LOGO_HD_image.png
- Group: IN | Entertainment
- Stream: https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/in/YuppTV/ZeeBanglaHD.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.042s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## DD National HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="DDNational.in@HD" tvg-name="DD National HD KBCT" tvg-logo="https://ltsk-cdn.s3.eu-west-1.amazonaws.com/jumpstart/Temp_Live/cdn/HLS/Channel/transparentImages/DD%20National.png" group-title="IN | Entertainment",DD National HD KBCT
- tvg-name: DD National HD KBCT
- tvg-id: DDNational.in@HD
- Logo: https://ltsk-cdn.s3.eu-west-1.amazonaws.com/jumpstart/Temp_Live/cdn/HLS/Channel/transparentImages/DD%20National.png
- Group: IN | Entertainment
- Stream: https://fta.ektv.in/live/15/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.759s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Aakaash Aath KBCT
- EXTINF: #EXTINF:-1 tvg-id="AakaashAath.in@SD" tvg-name="Aakaash Aath KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s142510_ld_h15_ab.png?lock=720x540" group-title="IN | Entertainment",Aakaash Aath KBCT
- tvg-name: Aakaash Aath KBCT
- tvg-id: AakaashAath.in@SD
- Logo: https://dtil.tmsimg.com/assets/s142510_ld_h15_ab.png?lock=720x540
- Group: IN | Entertainment
- Stream: https://cdn.pishow.tv/ott/live/969/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.842s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Alright! TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="AlrightTV.in@SD" tvg-name="Alright! TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/alrght.png" group-title="IN | Entertainment",Alright! TV KBCT
- tvg-name: Alright! TV KBCT
- tvg-id: AlrightTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/alrght.png
- Group: IN | Entertainment
- Stream: https://d3c7vdfq3tyeyw.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/rusk_media/v1/channel/ruskmedia/germane.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.627s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Amrita TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="AmritaTV.in@SD" tvg-name="Amrita TV KBCT" tvg-logo="https://i.imgur.com/WdSjlPl.png" group-title="IN | Entertainment",Amrita TV KBCT
- tvg-name: Amrita TV KBCT
- tvg-id: AmritaTV.in@SD
- Logo: https://i.imgur.com/WdSjlPl.png
- Group: IN | Entertainment
- Stream: https://ddash74r36xqp.cloudfront.net/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.139s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Anjan TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="AnjanTV.in@SD" tvg-name="Anjan TV KBCT" tvg-logo="https://i.imgur.com/sh0yFSf.png" group-title="IN | Entertainment",Anjan TV KBCT
- tvg-name: Anjan TV KBCT
- tvg-id: AnjanTV.in@SD
- Logo: https://i.imgur.com/sh0yFSf.png
- Group: IN | Entertainment
- Stream: https://anjan.vstream.online/anjanorg/ngrp:anjan_hdall/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.741s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Asianet HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="Asianet.in@HD" tvg-name="Asianet HD KBCT" tvg-logo="https://i.imgur.com/Wv7MOzg.png" group-title="IN | Entertainment",Asianet HD KBCT
- tvg-name: Asianet HD KBCT
- tvg-id: Asianet.in@HD
- Logo: https://i.imgur.com/Wv7MOzg.png
- Group: IN | Entertainment
- Stream: https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starasianet.smil/chunklist_b1928000.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.049s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Asianet Middle East KBCT
- EXTINF: #EXTINF:-1 tvg-id="AsianetMiddleEast.in@SD" tvg-name="Asianet Middle East KBCT" tvg-logo="https://i.imgur.com/du9iZ0s.png" group-title="IN | Entertainment",Asianet Middle East KBCT
- tvg-name: Asianet Middle East KBCT
- tvg-id: AsianetMiddleEast.in@SD
- Logo: https://i.imgur.com/du9iZ0s.png
- Group: IN | Entertainment
- Stream: https://fta.ektv.in/live/697/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.056s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Big Magic KBCT
- EXTINF: #EXTINF:-1 tvg-id="BigMagic.in@SD" tvg-name="Big Magic KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG002YJ850.png?lock=720x540" group-title="IN | Entertainment",Big Magic KBCT
- tvg-name: Big Magic KBCT
- tvg-id: BigMagic.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG002YJ850.png?lock=720x540
- Group: IN | Entertainment
- Stream: http://103.175.73.12:8080/live/13/13_0.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.446s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Bollywood Masala KBCT
- EXTINF: #EXTINF:-1 tvg-id="BollywoodMasala.in@SD" tvg-name="Bollywood Masala KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/bollywoodmasala.png" group-title="IN | Entertainment",Bollywood Masala KBCT
- tvg-name: Bollywood Masala KBCT
- tvg-id: BollywoodMasala.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/bollywoodmasala.png
- Group: IN | Entertainment
- Stream: https://lamhas.net/bollywoodmasala/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.439s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## CCTV Kunnamkulam KBCT
- EXTINF: #EXTINF:-1 tvg-id="CCTVKunnamkulam.in@SD" tvg-name="CCTV Kunnamkulam KBCT" tvg-logo="https://i.ibb.co/ndPywxZ/cctv-logo.jpg" group-title="IN | Entertainment",CCTV Kunnamkulam KBCT
- tvg-name: CCTV Kunnamkulam KBCT
- tvg-id: CCTVKunnamkulam.in@SD
- Logo: https://i.ibb.co/ndPywxZ/cctv-logo.jpg
- Group: IN | Entertainment
- Stream: https://96vd9q4kyxq7-hls-live.5centscdn.com/livestream/f25aeb3e9210967d546a077de6e105e4.sdp/chunks.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.22s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Cine Jomjomat KBCT
- EXTINF: #EXTINF:-1 tvg-id="CineJomjomat.in@SD" tvg-name="Cine Jomjomat KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Cine_Jomjomat.png" group-title="IN | Entertainment",Cine Jomjomat KBCT
- tvg-name: Cine Jomjomat KBCT
- tvg-id: CineJomjomat.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Cine_Jomjomat.png
- Group: IN | Entertainment
- Stream: https://amg13779-amg13779c1-amgplt0016.playout.now3.amagi.tv/ts-eu-w1-n2/playlist/amg13779-amg13779c1-amgplt0016/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.131s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Citi Channel Online KBCT
- EXTINF: #EXTINF:-1 tvg-id="CitiChannelOnline.in@SD" tvg-name="Citi Channel Online KBCT" tvg-logo="https://tataprime.wordpress.com/wp-content/uploads/2024/04/20240404_2325294121001855085015262.png?utm_source=chatgpt.com" group-title="IN | Entertainment",Citi Channel Online KBCT
- tvg-name: Citi Channel Online KBCT
- tvg-id: CitiChannelOnline.in@SD
- Logo: https://tataprime.wordpress.com/wp-content/uploads/2024/04/20240404_2325294121001855085015262.png?utm_source=chatgpt.com
- Group: IN | Entertainment
- Stream: http://cloud.logichost.in:1935/live/citi/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.989s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## City Channel HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="CityChannelHD.in@SD" tvg-name="City Channel HD KBCT" tvg-logo="https://play-lh.googleusercontent.com/i1oMnqeHg0lx5Dz-cndC9KWlDiwcY12_fif6YIVRYWZbw2CgpuGzabrWTPeh2aAa61PYXxSvWPtYlbSOLPbYmDs" group-title="IN | Entertainment",City Channel HD KBCT
- tvg-name: City Channel HD KBCT
- tvg-id: CityChannelHD.in@SD
- Logo: https://play-lh.googleusercontent.com/i1oMnqeHg0lx5Dz-cndC9KWlDiwcY12_fif6YIVRYWZbw2CgpuGzabrWTPeh2aAa61PYXxSvWPtYlbSOLPbYmDs
- Group: IN | Entertainment
- Stream: https://live.skystream.in/live/citytv2924/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.207s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## City Vision Kannur KBCT
- EXTINF: #EXTINF:-1 tvg-id="CityVisionKannur.in@SD" tvg-name="City Vision Kannur KBCT" tvg-logo="https://play-lh.googleusercontent.com/eO1Si1pAb0f-4E5ZTHqOCvIrcVEtNBOgex-Y6lRQTYaV04mbjQpm4oJKmv42CIM5L12bdbmH6Voh7dXZk6ZW=w240-h480" group-title="IN | Entertainment",City Vision Kannur KBCT
- tvg-name: City Vision Kannur KBCT
- tvg-id: CityVisionKannur.in@SD
- Logo: https://play-lh.googleusercontent.com/eO1Si1pAb0f-4E5ZTHqOCvIrcVEtNBOgex-Y6lRQTYaV04mbjQpm4oJKmv42CIM5L12bdbmH6Voh7dXZk6ZW=w240-h480
- Group: IN | Entertainment
- Stream: https://live.skystream.in/live/citykannurcity/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.294s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Darshana TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="DarshanaTV.in@SD" tvg-name="Darshana TV KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s142774_ld_h15_aa.png?lock=720x540" group-title="IN | Entertainment",Darshana TV KBCT
- tvg-name: Darshana TV KBCT
- tvg-id: DarshanaTV.in@SD
- Logo: https://dtil.tmsimg.com/assets/s142774_ld_h15_aa.png?lock=720x540
- Group: IN | Entertainment
- Stream: https://cdn.pishow.tv/ott/live/1453/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.731s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## DD Malayalam KBCT
- EXTINF: #EXTINF:-1 tvg-id="DDMalayalam.in@SD" tvg-name="DD Malayalam KBCT" tvg-logo="https://i.postimg.cc/BZjmjJJs/DD-Malayalam.png" group-title="IN | Entertainment",DD Malayalam KBCT
- tvg-name: DD Malayalam KBCT
- tvg-id: DDMalayalam.in@SD
- Logo: https://i.postimg.cc/BZjmjJJs/DD-Malayalam.png
- Group: IN | Entertainment
- Stream: https://fta.ektv.in/live/680/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.786s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Desi Channel KBCT
- EXTINF: #EXTINF:-1 tvg-id="DesiChannel.in@SD" tvg-name="Desi Channel KBCT" tvg-logo="https://desichannel.in/wp-content/uploads/2025/01/desi-channel.png" group-title="IN | Entertainment",Desi Channel KBCT
- tvg-name: Desi Channel KBCT
- tvg-id: DesiChannel.in@SD
- Logo: https://desichannel.in/wp-content/uploads/2025/01/desi-channel.png
- Group: IN | Entertainment
- Stream: https://desichannel.kableone.com/desichannel/master.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_400, http_400, http_400
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Discovery Channel (India) HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="DiscoveryChannel.in@HD" tvg-name="Discovery Channel (India) HD KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s159106_ld_h15_aa.png?lock=720x540" group-title="IN | Entertainment",Discovery Channel (India) HD KBCT
- tvg-name: Discovery Channel (India) HD KBCT
- tvg-id: DiscoveryChannel.in@HD
- Logo: https://dtil.tmsimg.com/assets/s159106_ld_h15_aa.png?lock=720x540
- Group: IN | Entertainment
- Stream: http://45.251.32.131:8096/DISCOVERY_HD/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.458s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Drishya TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="DrishyaTV.in@SD" tvg-name="Drishya TV KBCT" tvg-logo="https://play-lh.googleusercontent.com/P1gCOSlZjwEzxi6wy4zcvqYwBf6SdTXiGhnuIAIW8lNu9Ka-v28vXz2vUFqwFXQH6mCeFkQdphJVjYK0Qj30hQ=w240-h480-rw" group-title="IN | Entertainment",Drishya TV KBCT
- tvg-name: Drishya TV KBCT
- tvg-id: DrishyaTV.in@SD
- Logo: https://play-lh.googleusercontent.com/P1gCOSlZjwEzxi6wy4zcvqYwBf6SdTXiGhnuIAIW8lNu9Ka-v28vXz2vUFqwFXQH6mCeFkQdphJVjYK0Qj30hQ=w240-h480-rw
- Group: IN | Entertainment
- Stream: https://live.skystream.in/live/drishya5060/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.29s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Drisya News Pala KBCT
- EXTINF: #EXTINF:-1 tvg-id="DrisyaNewsPala.in@SD" tvg-name="Drisya News Pala KBCT" tvg-logo="https://play-lh.googleusercontent.com/9HetsKoBEAixDgC6P9kKuy7EqiPmd2wUewuaD0-DuDbBxrHmQPTGIsc6DtZd5nmj5pod-mHLlIWJMOFlsC0XPWA" group-title="IN | Entertainment",Drisya News Pala KBCT
- tvg-name: Drisya News Pala KBCT
- tvg-id: DrisyaNewsPala.in@SD
- Logo: https://play-lh.googleusercontent.com/9HetsKoBEAixDgC6P9kKuy7EqiPmd2wUewuaD0-DuDbBxrHmQPTGIsc6DtZd5nmj5pod-mHLlIWJMOFlsC0XPWA
- Group: IN | Entertainment
- Stream: https://live.skystream.in/live/DrisyaPala2924/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.294s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Drisya TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="DrisyaTV.in@SD" tvg-name="Drisya TV KBCT" tvg-logo="https://play-lh.googleusercontent.com/8O2ugQ2n4Y3Mt8j4sfTd52RizgIJwbu7U1mtF3Fk1hDbXc3yIGgvFqriLoO2InOX0ajgwaITdnGJV_w6HRac0Q" group-title="IN | Entertainment",Drisya TV KBCT
- tvg-name: Drisya TV KBCT
- tvg-id: DrisyaTV.in@SD
- Logo: https://play-lh.googleusercontent.com/8O2ugQ2n4Y3Mt8j4sfTd52RizgIJwbu7U1mtF3Fk1hDbXc3yIGgvFqriLoO2InOX0ajgwaITdnGJV_w6HRac0Q
- Group: IN | Entertainment
- Stream: https://live.skystream.in/live/drishyakarunagapally/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.287s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## E 24 KBCT
- EXTINF: #EXTINF:-1 tvg-id="E24.in@SD" tvg-name="E 24 KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_E24/images/LOGO_HD/image.png" group-title="IN | Entertainment",E 24 KBCT
- tvg-name: E 24 KBCT
- tvg-id: E24.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_E24/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://amg13643-amg13643c2-amgplt0016.playout.now3.amagi.tv/ts-eu-w1-n2/playlist/amg13643-amg13643c2-amgplt0016/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.139s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Enterr 10 Bangla KBCT
- EXTINF: #EXTINF:-1 tvg-id="Enterr10Bangla.in@SD" tvg-name="Enterr 10 Bangla KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ENTERR10_BANGLA/images/LOGO_HD/image.png" group-title="IN | Entertainment",Enterr 10 Bangla KBCT
- tvg-name: Enterr 10 Bangla KBCT
- tvg-id: Enterr10Bangla.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ENTERR10_BANGLA/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://amg01448-samsungin-enterr10bangla-samsungin-ad-gg.amagi.tv/playlist/amg01448-samsungin-enterr10bangla-samsungin/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.179s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Epic Bharat Digital KBCT
- EXTINF: #EXTINF:-1 tvg-id="EpicBharat.in@Digital" tvg-name="Epic Bharat Digital KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG0032BW6T.png?lock=720x540" group-title="IN | Entertainment",Epic Bharat Digital KBCT
- tvg-name: Epic Bharat Digital KBCT
- tvg-id: EpicBharat.in@Digital
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG0032BW6T.png?lock=720x540
- Group: IN | Entertainment
- Stream: https://dt4psgz92awc5.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/naazara_tv/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.639s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Epic TV Digital KBCT
- EXTINF: #EXTINF:-1 tvg-id="EpicTV.in@Digital" tvg-name="Epic TV Digital KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_EPIC/images/LOGO_HD/image.png" group-title="IN | Entertainment",Epic TV Digital KBCT
- tvg-name: Epic TV Digital KBCT
- tvg-id: EpicTV.in@Digital
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_EPIC/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://d1fodel5fjpe8b.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/pb-68r9vf9490xt2/master.m3u8?ads.ads_cdn=cf&ads.cdn=cf
- Tier: STRONG (3/3 passed)
- Average latency: 0.727s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ETV Comedy KBCT
- EXTINF: #EXTINF:-1 tvg-id="ETVComedy.in@HD" tvg-name="ETV Comedy KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/ETV_Comedy.png" group-title="IN | Entertainment",ETV Comedy KBCT
- tvg-name: ETV Comedy KBCT
- tvg-id: ETVComedy.in@HD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/ETV_Comedy.png
- Group: IN | Entertainment
- Stream: https://cc-wie8j8y69d2uy.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-wie8j8y69d2uy/WWBI/Amagi/ETV_Comedy_IN/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.684s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ETV Josh KBCT
- EXTINF: #EXTINF:-1 tvg-id="ETVJosh.in@HD" tvg-name="ETV Josh KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/ETV_Josh.png" group-title="IN | Entertainment",ETV Josh KBCT
- tvg-name: ETV Josh KBCT
- tvg-id: ETVJosh.in@HD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/ETV_Josh.png
- Group: IN | Entertainment
- Stream: https://cc-uyh1ow5zouoio.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-uyh1ow5zouoio/WWBI/Amagi/ETV_Josh_IN/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.829s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ETV Plus HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="ETVPlus.in@HD" tvg-name="ETV Plus HD KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ETV_PLUS/images/LOGO_HD/image.png" group-title="IN | Entertainment",ETV Plus HD KBCT
- tvg-name: ETV Plus HD KBCT
- tvg-id: ETVPlus.in@HD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ETV_PLUS/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://d1qqzrxc7kpb0u.cloudfront.net/v1/50e3ae620bd6496cb3ac4294c877c36a/airtTA6RA.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.19s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ETV Telugu HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="ETVTelugu.in@HD" tvg-name="ETV Telugu HD KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ETV_HD/images/LOGO_HD/image.png" group-title="IN | Entertainment",ETV Telugu HD KBCT
- tvg-name: ETV Telugu HD KBCT
- tvg-id: ETVTelugu.in@HD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ETV_HD/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://d1qkhu31k9gfli.cloudfront.net/v1/a801314f85894ba289029d23aae579a7/airt16KSW.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.315s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Fakt Marathi KBCT
- EXTINF: #EXTINF:-1 tvg-id="FaktMarathi.in@SD" tvg-name="Fakt Marathi KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143038_ld_h15_aa.png?lock=720x540" group-title="IN | Entertainment",Fakt Marathi KBCT
- tvg-name: Fakt Marathi KBCT
- tvg-id: FaktMarathi.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143038_ld_h15_aa.png?lock=720x540
- Group: IN | Entertainment
- Stream: https://fta.ektv.in/live/188/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.718s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Friends TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="FriendsTV.in@SD" tvg-name="Friends TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Friends_TV.png" group-title="IN | Entertainment",Friends TV KBCT
- tvg-name: Friends TV KBCT
- tvg-id: FriendsTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Friends_TV.png
- Group: IN | Entertainment
- Stream: https://server.playontv.in/friendstv/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.639s
- Probe results: http_404, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Gangaur TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="GangaurTV.in@SD" tvg-name="Gangaur TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Gangaur.png" group-title="IN | Entertainment",Gangaur TV KBCT
- tvg-name: Gangaur TV KBCT
- tvg-id: GangaurTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Gangaur.png
- Group: IN | Entertainment
- Stream: https://pbgangaur.wiseplayout.com/Gangaur/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.306s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## GTC Punjabi US KBCT
- EXTINF: #EXTINF:-1 tvg-id="GTCPunjabi.in@US" tvg-name="GTC Punjabi US KBCT" tvg-logo="https://media.thegtcnetwork.com/uploads/gtc-pujabin-s.jpg" group-title="IN | Entertainment",GTC Punjabi US KBCT
- tvg-name: GTC Punjabi US KBCT
- tvg-id: GTCPunjabi.in@US
- Logo: https://media.thegtcnetwork.com/uploads/gtc-pujabin-s.jpg
- Group: IN | Entertainment
- Stream: https://neotv.ottlive.co.in/gtcpunjabiusa/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.305s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Hi Dost! KBCT
- EXTINF: #EXTINF:-1 tvg-id="HiDost.in@SD" tvg-name="Hi Dost! KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Hi_Dost.png" group-title="IN | Entertainment",Hi Dost! KBCT
- tvg-name: Hi Dost! KBCT
- tvg-id: HiDost.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Hi_Dost.png
- Group: IN | Entertainment
- Stream: https://cdn.pishow.tv/ott/live/224/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.904s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Jaihind TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="JaihindTV.in@SD" tvg-name="Jaihind TV KBCT" tvg-logo="https://i.imgur.com/NaiA73p.png" group-title="IN | Entertainment",Jaihind TV KBCT
- tvg-name: Jaihind TV KBCT
- tvg-id: JaihindTV.in@SD
- Logo: https://i.imgur.com/NaiA73p.png
- Group: IN | Entertainment
- Stream: https://fta.ektv.in/live/700/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.759s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## K7 Keralam Channel KBCT
- EXTINF: #EXTINF:-1 tvg-id="K7KeralamChannel.in@SD" tvg-name="K7 Keralam Channel KBCT" tvg-logo="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR9HJ1d-xOsWKg7ZYyU7algdOhJspVrXQUvQnCxqKfsrw&s=10" group-title="IN | Entertainment",K7 Keralam Channel KBCT
- tvg-name: K7 Keralam Channel KBCT
- tvg-id: K7KeralamChannel.in@SD
- Logo: https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR9HJ1d-xOsWKg7ZYyU7algdOhJspVrXQUvQnCxqKfsrw&s=10
- Group: IN | Entertainment
- Stream: https://live.skystream.in/live/keralam2742/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.281s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Kalaignar Murasu KBCT
- EXTINF: #EXTINF:-1 tvg-id="KalaignarMurasu.in@SD" tvg-name="Kalaignar Murasu KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143561_ld_h15_aa.png?lock=720x540" group-title="IN | Entertainment",Kalaignar Murasu KBCT
- tvg-name: Kalaignar Murasu KBCT
- tvg-id: KalaignarMurasu.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143561_ld_h15_aa.png?lock=720x540
- Group: IN | Entertainment
- Stream: https://yuppmedtaorire.akamaized.net/v1/master/a0d007312bfd99c47f76b77ae26b1ccdaae76cb1/murasu_nim_https/050522/murasu/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.169s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Kasargod Vision KBCT
- EXTINF: #EXTINF:-1 tvg-id="KasargodVision.in@SD" tvg-name="Kasargod Vision KBCT" tvg-logo="https://coakerala.com/wp-content/uploads/2014/11/KSD-VISION-district-channel.jpg" group-title="IN | Entertainment",Kasargod Vision KBCT
- tvg-name: Kasargod Vision KBCT
- tvg-id: KasargodVision.in@SD
- Logo: https://coakerala.com/wp-content/uploads/2014/11/KSD-VISION-district-channel.jpg
- Group: IN | Entertainment
- Stream: https://live.skystream.in/live/kasaragodvsn/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.29s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## KCN Kasargod KBCT
- EXTINF: #EXTINF:-1 tvg-id="KCNKasargod.in@SD" tvg-name="KCN Kasargod KBCT" tvg-logo="https://play-lh.googleusercontent.com/sfxGAj8et5iKbygQ7Plp6gSvsvLodM4b7HU0K_1dx_etJMo3FUEIkf0z7KdWTEb-Gwhx5Vz9bQjpB8g_oz6jry0=w240-h480" group-title="IN | Entertainment",KCN Kasargod KBCT
- tvg-name: KCN Kasargod KBCT
- tvg-id: KCNKasargod.in@SD
- Logo: https://play-lh.googleusercontent.com/sfxGAj8et5iKbygQ7Plp6gSvsvLodM4b7HU0K_1dx_etJMo3FUEIkf0z7KdWTEb-Gwhx5Vz9bQjpB8g_oz6jry0=w240-h480
- Group: IN | Entertainment
- Stream: https://live.skystream.in/live/kcnksrgod/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.289s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Kerala Vision KBCT
- EXTINF: #EXTINF:-1 tvg-id="KeralaVision.in@SD" tvg-name="Kerala Vision KBCT" tvg-logo="https://i.imgur.com/SWNjyyp.png" group-title="IN | Entertainment",Kerala Vision KBCT
- tvg-name: Kerala Vision KBCT
- tvg-id: KeralaVision.in@SD
- Logo: https://i.imgur.com/SWNjyyp.png
- Group: IN | Entertainment
- Stream: https://cdn.pishow.tv/ott/live/243/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.741s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Khushboo Bangla KBCT
- EXTINF: #EXTINF:-1 tvg-id="KhushbooBangla.in@SD" tvg-name="Khushboo Bangla KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_KHUSHBOO_BANGLA/images/LOGO_HD/image.png" group-title="IN | Entertainment",Khushboo Bangla KBCT
- tvg-name: Khushboo Bangla KBCT
- tvg-id: KhushbooBangla.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_KHUSHBOO_BANGLA/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://cdn.pishow.tv/ott/live/1473/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.7s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Maha Punjabi KBCT
- EXTINF: #EXTINF:-1 tvg-id="MahaPunjabi.in@SD" tvg-name="Maha Punjabi KBCT" tvg-logo="https://i.imgur.com/AWUcSb8.png" group-title="IN | Entertainment",Maha Punjabi KBCT
- tvg-name: Maha Punjabi KBCT
- tvg-id: MahaPunjabi.in@SD
- Logo: https://i.imgur.com/AWUcSb8.png
- Group: IN | Entertainment
- Stream: https://cdn.pishow.tv/ott/live/1521/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.729s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Mahaa Max KBCT
- EXTINF: #EXTINF:-1 tvg-id="MahaaMax.in@SD" tvg-name="Mahaa Max KBCT" tvg-logo="https://objectstorage.ap-mumbai-1.oraclecloud.com/p/7Eg7LPw1gBcncVDrfwf__7yyrg13awaU6DmMk4gutavGYZgoAuAziv8e0aSEdU4G/n/bmaqqlwez184/b/GTPL_CHANNEL_LOGO/o/gtpl/MAHAA+MAX+LOGO.png" group-title="IN | Entertainment",Mahaa Max KBCT
- tvg-name: Mahaa Max KBCT
- tvg-id: MahaaMax.in@SD
- Logo: https://objectstorage.ap-mumbai-1.oraclecloud.com/p/7Eg7LPw1gBcncVDrfwf__7yyrg13awaU6DmMk4gutavGYZgoAuAziv8e0aSEdU4G/n/bmaqqlwez184/b/GTPL_CHANNEL_LOGO/o/gtpl/MAHAA+MAX+LOGO.png
- Group: IN | Entertainment
- Stream: https://mumbai-edge.smartplaytv.in/MahaMax/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.882s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Malabar Channel Live KBCT
- EXTINF: #EXTINF:-1 tvg-id="MalabarChannelLive.in@SD" tvg-name="Malabar Channel Live KBCT" tvg-logo="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSSPFzHWrn0TmwqUhDbAOQkqLanx7qh-VSfeqLWub6NTQ&s=10" group-title="IN | Entertainment",Malabar Channel Live KBCT
- tvg-name: Malabar Channel Live KBCT
- tvg-id: MalabarChannelLive.in@SD
- Logo: https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSSPFzHWrn0TmwqUhDbAOQkqLanx7qh-VSfeqLWub6NTQ&s=10
- Group: IN | Entertainment
- Stream: http://cloud.logichost.in:1935/live/malabarnews/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.901s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Malabar Plus KBCT
- EXTINF: #EXTINF:-1 tvg-id="MalabarPlus.in@SD" tvg-name="Malabar Plus KBCT" tvg-logo="https://i.ibb.co/p6kf0FfH/1000151556.png" group-title="IN | Entertainment",Malabar Plus KBCT
- tvg-name: Malabar Plus KBCT
- tvg-id: MalabarPlus.in@SD
- Logo: https://i.ibb.co/p6kf0FfH/1000151556.png
- Group: IN | Entertainment
- Stream: http://cloud.logichost.in:1935/live/mplus/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.972s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Malappuram Cable Vision KBCT
- EXTINF: #EXTINF:-1 tvg-id="MalappuramCableVision.in@SD" tvg-name="Malappuram Cable Vision KBCT" tvg-logo="https://cdn.aptoide.com/imgs/f/c/d/fcdcdfe7f3ced7623f252e9ea0080374_icon.png" group-title="IN | Entertainment",Malappuram Cable Vision KBCT
- tvg-name: Malappuram Cable Vision KBCT
- tvg-id: MalappuramCableVision.in@SD
- Logo: https://cdn.aptoide.com/imgs/f/c/d/fcdcdfe7f3ced7623f252e9ea0080374_icon.png
- Group: IN | Entertainment
- Stream: http://cloud.logichost.in:1935/live/mcvlive/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.871s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Mango (India) KBCT
- EXTINF: #EXTINF:-1 tvg-id="Mango.in@SD" tvg-name="Mango (India) KBCT" tvg-logo="https://i.imgur.com/neZm4CY.png" group-title="IN | Entertainment",Mango (India) KBCT
- tvg-name: Mango (India) KBCT
- tvg-id: Mango.in@SD
- Logo: https://i.imgur.com/neZm4CY.png
- Group: IN | Entertainment
- Stream: https://stmv6.voxtvhd.com.br/cinehindi/cinehindi/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.264s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Mango Mobile TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="MangoMobileTV.in@HD" tvg-name="Mango Mobile TV KBCT" tvg-logo="https://dvvlqr1rtlak3.cloudfront.net/Mango/MANGOTVLOGO.jpg" group-title="IN | Entertainment",Mango Mobile TV KBCT
- tvg-name: Mango Mobile TV KBCT
- tvg-id: MangoMobileTV.in@HD
- Logo: https://dvvlqr1rtlak3.cloudfront.net/Mango/MANGOTVLOGO.jpg
- Group: IN | Entertainment
- Stream: https://amg01911-mangotv-amg01911c1-xiaomi-in-1270.playouts.now.amagi.tv/playlist/amg01911-mangomassmedia-mangotv-xiaomiin/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.084s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Manoranjan Prime KBCT
- EXTINF: #EXTINF:-1 tvg-id="ManoranjanPrime.in@SD" tvg-name="Manoranjan Prime KBCT" tvg-logo="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjrGNUi4TMw8UslbIJF1ja-NrA1Ps656h9cxrj6aTfl3Cm-_C2gxtBBAKz-fLdPk7rJ0YrXfNvcQaBSDFTUdPgSYt8sBA0xn4aSMPnl-J2hiKa7P3Ybjd3BlE3XjoAJ0d7HNvhy8mZFDbf1JfAdMVBpdnPBuim3y3x0zMw1D3ryOw3NCoOsPA5fMMplPbU/s500/manoranjan-prime-tv-schedule-on-dd-freedish.jpg" group-title="IN | Entertainment",Manoranjan Prime KBCT
- tvg-name: Manoranjan Prime KBCT
- tvg-id: ManoranjanPrime.in@SD
- Logo: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjrGNUi4TMw8UslbIJF1ja-NrA1Ps656h9cxrj6aTfl3Cm-_C2gxtBBAKz-fLdPk7rJ0YrXfNvcQaBSDFTUdPgSYt8sBA0xn4aSMPnl-J2hiKa7P3Ybjd3BlE3XjoAJ0d7HNvhy8mZFDbf1JfAdMVBpdnPBuim3y3x0zMw1D3ryOw3NCoOsPA5fMMplPbU/s500/manoranjan-prime-tv-schedule-on-dd-freedish.jpg
- Group: IN | Entertainment
- Stream: https://cdn.pishow.tv/ott/live/1474/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.676s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Manoranjan TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="ManoranjanTV.in@SD" tvg-name="Manoranjan TV KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_MANORANJAN_TV/images/LOGO_HD/image.png" group-title="IN | Entertainment",Manoranjan TV KBCT
- tvg-name: Manoranjan TV KBCT
- tvg-id: ManoranjanTV.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_MANORANJAN_TV/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://cdn.pishow.tv/ott/live/1013/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.027s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Marutam TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="MarutamTV.in@SD" tvg-name="Marutam TV KBCT" tvg-logo="https://i.imgur.com/cFNw4Af.png" group-title="IN | Entertainment",Marutam TV KBCT
- tvg-name: Marutam TV KBCT
- tvg-id: MarutamTV.in@SD
- Logo: https://i.imgur.com/cFNw4Af.png
- Group: IN | Entertainment
- Stream: https://mntv.livebox.co.in/mntvhls/live.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.946s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Mazhavil Manorama HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="MazhavilManorama.in@HD" tvg-name="Mazhavil Manorama HD KBCT" tvg-logo="https://i.imgur.com/fjgzW20.png" group-title="IN | Entertainment",Mazhavil Manorama HD KBCT
- tvg-name: Mazhavil Manorama HD KBCT
- tvg-id: MazhavilManorama.in@HD
- Logo: https://i.imgur.com/fjgzW20.png
- Group: IN | Entertainment
- Stream: https://fta.ektv.in/live/245/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.754s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Media Today News HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="MediaTodayNewsHD.in@SD" tvg-name="Media Today News HD KBCT" tvg-logo="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRt8NN2CHm8hxb4cvs3MVWnHwk7bPKROjAgKhSBAH1b2CZo9Aw-eyXS_KgY&s=10" group-title="IN | Entertainment",Media Today News HD KBCT
- tvg-name: Media Today News HD KBCT
- tvg-id: MediaTodayNewsHD.in@SD
- Logo: https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRt8NN2CHm8hxb4cvs3MVWnHwk7bPKROjAgKhSBAH1b2CZo9Aw-eyXS_KgY&s=10
- Group: IN | Entertainment
- Stream: https://live.skystream.in/live/mediatday/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.292s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## MH One Dil Se KBCT
- EXTINF: #EXTINF:-1 tvg-id="MHOneDilSe.in@SD" tvg-name="MH One Dil Se KBCT" tvg-logo="https://dilse.mhone.in/wp-content/uploads/2022/02/MH-ONE-dil-se-LOGO-white-copy.png" group-title="IN | Entertainment",MH One Dil Se KBCT
- tvg-name: MH One Dil Se KBCT
- tvg-id: MHOneDilSe.in@SD
- Logo: https://dilse.mhone.in/wp-content/uploads/2022/02/MH-ONE-dil-se-LOGO-white-copy.png
- Group: IN | Entertainment
- Stream: https://fta.ektv.in/live/351/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.718s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## MK Six KBCT
- EXTINF: #EXTINF:-1 tvg-id="MKSix.in@SD" tvg-name="MK Six KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/MK_Six.png" group-title="IN | Entertainment",MK Six KBCT
- tvg-name: MK Six KBCT
- tvg-id: MKSix.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/MK_Six.png
- Group: IN | Entertainment
- Stream: https://mumt06.tangotv.in/qYyB8fXVMKSIX/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.926s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## MTV (India) KBCT
- EXTINF: #EXTINF:-1 tvg-id="MTV.in@SD" tvg-name="MTV (India) KBCT" tvg-logo="https://static.wikia.nocookie.net/logopedia/images/d/d2/MTV_2021_%283D%29_%28Print%29.svg/revision/latest?cb=20220218200449" group-title="IN | Entertainment",MTV (India) KBCT
- tvg-name: MTV (India) KBCT
- tvg-id: MTV.in@SD
- Logo: https://static.wikia.nocookie.net/logopedia/images/d/d2/MTV_2021_%283D%29_%28Print%29.svg/revision/latest?cb=20220218200449
- Group: IN | Entertainment
- Stream: https://da86m1sqpm3o0.cloudfront.net/28072023/smil:mtvindia.smil/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.023s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Namma Bangalore KBCT
- EXTINF: #EXTINF:-1 tvg-id="NammaBangalore.in@SD" tvg-name="Namma Bangalore KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Namma_Bangalore.png" group-title="IN | Entertainment",Namma Bangalore KBCT
- tvg-name: Namma Bangalore KBCT
- tvg-id: NammaBangalore.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Namma_Bangalore.png
- Group: IN | Entertainment
- Stream: https://stream.ottlive.co.in/nammatv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.094s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Nattuvartha KBCT
- EXTINF: #EXTINF:-1 tvg-id="Nattuvartha.in@SD" tvg-name="Nattuvartha KBCT" tvg-logo="https://play-lh.googleusercontent.com/JE-7AIjcXGkR-Mx9aeKdqXcwOScBGKSS7HdQmr6lOEpeU7Xle8SwY59Vv0iH4YyhW7CjySJaHJyN1iky2zun" group-title="IN | Entertainment",Nattuvartha KBCT
- tvg-name: Nattuvartha KBCT
- tvg-id: Nattuvartha.in@SD
- Logo: https://play-lh.googleusercontent.com/JE-7AIjcXGkR-Mx9aeKdqXcwOScBGKSS7HdQmr6lOEpeU7Xle8SwY59Vv0iH4YyhW7CjySJaHJyN1iky2zun
- Group: IN | Entertainment
- Stream: https://live.skystream.in/live/nattuvartha5945/tracks-v1a1/mono.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.288s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Nepal 1 KBCT
- EXTINF: #EXTINF:-1 tvg-id="Nepal1.in@SD" tvg-name="Nepal 1 KBCT" tvg-logo="https://i.ibb.co/bMZpdbYJ/Nepal-1.png" group-title="IN | Entertainment",Nepal 1 KBCT
- tvg-name: Nepal 1 KBCT
- tvg-id: Nepal1.in@SD
- Logo: https://i.ibb.co/bMZpdbYJ/Nepal-1.png
- Group: IN | Entertainment
- Stream: https://cdn.pishow.tv/ott/live/1490/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.98s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Network Payyanur KBCT
- EXTINF: #EXTINF:-1 tvg-id="NetworkPayyanur.in@SD" tvg-name="Network Payyanur KBCT" tvg-logo="https://play-lh.googleusercontent.com/xIfTwT6zDR2ZIXzHQww22f4pf6uahuDe_f0qexCJfKgvf4QD34g-RPAEPj5BVW6HjCldWcO9d8af93mDZAX0" group-title="IN | Entertainment",Network Payyanur KBCT
- tvg-name: Network Payyanur KBCT
- tvg-id: NetworkPayyanur.in@SD
- Logo: https://play-lh.googleusercontent.com/xIfTwT6zDR2ZIXzHQww22f4pf6uahuDe_f0qexCJfKgvf4QD34g-RPAEPj5BVW6HjCldWcO9d8af93mDZAX0
- Group: IN | Entertainment
- Stream: https://live.skystream.in/live/networkpayyanur/index.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## New Vision HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewVisionHD.in@SD" tvg-name="New Vision HD KBCT" tvg-logo="https://i.ibb.co/Sw4cdy9b/new-vision-hd.jpg" group-title="IN | Entertainment",New Vision HD KBCT
- tvg-name: New Vision HD KBCT
- tvg-id: NewVisionHD.in@SD
- Logo: https://i.ibb.co/Sw4cdy9b/new-vision-hd.jpg
- Group: IN | Entertainment
- Stream: https://live.skystream.in/live/newvision2924/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.289s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NewStar KBCT
- EXTINF: #EXTINF:-1 tvg-id="NewStar.in@SD" tvg-name="NewStar KBCT" tvg-logo="https://play-lh.googleusercontent.com/JLiLXoTU8b57K5qjOdLZ_vlsZ45DpKdVOsobf9WIOYuX9MzEztvmdnTDJOSjnasmOlC4ZblYfgBb7nYYz2fBZw=w240-h480-rw" group-title="IN | Entertainment",NewStar KBCT
- tvg-name: NewStar KBCT
- tvg-id: NewStar.in@SD
- Logo: https://play-lh.googleusercontent.com/JLiLXoTU8b57K5qjOdLZ_vlsZ45DpKdVOsobf9WIOYuX9MzEztvmdnTDJOSjnasmOlC4ZblYfgBb7nYYz2fBZw=w240-h480-rw
- Group: IN | Entertainment
- Stream: https://live.skystream.in/live/newsstar2924/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.289s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NM Media Channel HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="NMMediaChannelHD.in@SD" tvg-name="NM Media Channel HD KBCT" tvg-logo="https://play-lh.googleusercontent.com/bS6HNpsLqv-Irw64TaPYqk3o8AlMiA96GJjD8qUfIzgtoeC23CCLrGW5iReGh1jMlP7djBZhxsJ_2wFLWpHB" group-title="IN | Entertainment",NM Media Channel HD KBCT
- tvg-name: NM Media Channel HD KBCT
- tvg-id: NMMediaChannelHD.in@SD
- Logo: https://play-lh.googleusercontent.com/bS6HNpsLqv-Irw64TaPYqk3o8AlMiA96GJjD8qUfIzgtoeC23CCLrGW5iReGh1jMlP7djBZhxsJ_2wFLWpHB
- Group: IN | Entertainment
- Stream: https://live.skystream.in/live/newmedia2924/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.291s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NTC TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="NTCTV.in@SD" tvg-name="NTC TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/ntvtamil.png" group-title="IN | Entertainment",NTC TV KBCT
- tvg-name: NTC TV KBCT
- tvg-id: NTCTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/ntvtamil.png
- Group: IN | Entertainment
- Stream: https://galaxyott.live/hls/ntv.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## One Paschima KBCT
- EXTINF: #EXTINF:-1 tvg-id="OnePaschima.in@SD" tvg-name="One Paschima KBCT" tvg-logo="https://jiotv.catchup.cdn.jio.com/dare_images/images/One_Paschima.png" group-title="IN | Entertainment",One Paschima KBCT
- tvg-name: One Paschima KBCT
- tvg-id: OnePaschima.in@SD
- Logo: https://jiotv.catchup.cdn.jio.com/dare_images/images/One_Paschima.png
- Group: IN | Entertainment
- Stream: https://live.ekamraott.com/onepaschima/onepaschima/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.627s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Pasand TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="PasandTV.in@SD" tvg-name="Pasand TV KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG002NFYY1.png?lock=720x540" group-title="IN | Entertainment",Pasand TV KBCT
- tvg-name: Pasand TV KBCT
- tvg-id: PasandTV.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG002NFYY1.png?lock=720x540
- Group: IN | Entertainment
- Stream: https://d1msejlow1t3l4.cloudfront.net/fta/pasand/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.042s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Pear TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="PearTV.in@SD" tvg-name="Pear TV KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PEARS_TV/images/LOGO_HD/image.png" group-title="IN | Entertainment",Pear TV KBCT
- tvg-name: Pear TV KBCT
- tvg-id: PearTV.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PEARS_TV/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://fta.ektv.in/live/695/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.764s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Pitaara Comedy KBCT
- EXTINF: #EXTINF:-1 tvg-id="PitaaraComedy.in@SD" tvg-name="Pitaara Comedy KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/PitaaraComedy.png" group-title="IN | Entertainment",Pitaara Comedy KBCT
- tvg-name: Pitaara Comedy KBCT
- tvg-id: PitaaraComedy.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/PitaaraComedy.png
- Group: IN | Entertainment
- Stream: https://janya-pitaaralive.akamaized.net/ptnr-monitoring/v1/vglive-sk-217489/live/PitaaraComedy_15/chunks.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.564s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Polimer TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="PolimerTV.in@SD" tvg-name="Polimer TV KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143665_ld_h15_aa.png?lock=720x540" group-title="IN | Entertainment",Polimer TV KBCT
- tvg-name: Polimer TV KBCT
- tvg-id: PolimerTV.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143665_ld_h15_aa.png?lock=720x540
- Group: IN | Entertainment
- Stream: https://cdn.pishow.tv/ott/live/1241/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.114s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## PTC Punjabi Gold KBCT
- EXTINF: #EXTINF:-1 tvg-id="PTCPunjabiGold.in@SD" tvg-name="PTC Punjabi Gold KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PTC_PUNJABI_GOLD/images/LOGO_HD/image.png" group-title="IN | Entertainment",PTC Punjabi Gold KBCT
- tvg-name: PTC Punjabi Gold KBCT
- tvg-id: PTCPunjabiGold.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PTC_PUNJABI_GOLD/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/6e14bac6d0384e129521a4d005188bfb/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.29s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## PTC Punjabi HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="PTCPunjabi.in@HD" tvg-name="PTC Punjabi HD KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PTC_PUNJABI/images/LOGO_HD/image.png" group-title="IN | Entertainment",PTC Punjabi HD KBCT
- tvg-name: PTC Punjabi HD KBCT
- tvg-id: PTCPunjabi.in@HD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PTC_PUNJABI/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/3e22a9c278db4e3eb779afd42e41b0a6/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.179s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Pulari TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="PulariTV.in@SD" tvg-name="Pulari TV KBCT" tvg-logo="https://i.imgur.com/v5urG30.png" group-title="IN | Entertainment",Pulari TV KBCT
- tvg-name: Pulari TV KBCT
- tvg-id: PulariTV.in@SD
- Logo: https://i.imgur.com/v5urG30.png
- Group: IN | Entertainment
- Stream: https://mumbai-edge.smartplaytv.in/PulariTV/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.513s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Punjab Plus KBCT
- EXTINF: #EXTINF:-1 tvg-id="PunjabPlus.in@SD" tvg-name="Punjab Plus KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Punjab_Plus.png" group-title="IN | Entertainment",Punjab Plus KBCT
- tvg-name: Punjab Plus KBCT
- tvg-id: PunjabPlus.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Punjab_Plus.png
- Group: IN | Entertainment
- Stream: https://punjabplustv.akamaized.net/punjabplustv/master.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_400, http_400, http_400
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Punjabi TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="PunjabiTV.in@SD" tvg-name="Punjabi TV KBCT" tvg-logo="https://papaji.freetvindia.com/media/PunjabiTV.png" group-title="IN | Entertainment",Punjabi TV KBCT
- tvg-name: Punjabi TV KBCT
- tvg-id: PunjabiTV.in@SD
- Logo: https://papaji.freetvindia.com/media/PunjabiTV.png
- Group: IN | Entertainment
- Stream: https://samitaorigin.tangotv.in/PUNJABITV/SAMITAORIGIN/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.861s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Q TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="QTV.in@SD" tvg-name="Q TV KBCT" tvg-logo="https://www.theq.tv/wp-content/uploads/2023/10/The-Q-new-Logo.png" group-title="IN | Entertainment",Q TV KBCT
- tvg-name: Q TV KBCT
- tvg-id: QTV.in@SD
- Logo: https://www.theq.tv/wp-content/uploads/2023/10/The-Q-new-Logo.png
- Group: IN | Entertainment
- Stream: https://fta.ektv.in/live/25/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.698s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Raj TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="RajTV.in@SD" tvg-name="Raj TV KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_RAJ_TV/images/LOGO_HD/image.png" group-title="IN | Entertainment",Raj TV KBCT
- tvg-name: Raj TV KBCT
- tvg-id: RajTV.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_RAJ_TV/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://livestream.rajtv.tv/hlslive/Admin/px08241087/live/RAJTV/master_1.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 2.448s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Rupasi Bangla KBCT
- EXTINF: #EXTINF:-1 tvg-id="RupasiBangla.in@SD" tvg-name="Rupasi Bangla KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143733_ld_h15_aa.png?lock=720x540" group-title="IN | Entertainment",Rupasi Bangla KBCT
- tvg-name: Rupasi Bangla KBCT
- tvg-id: RupasiBangla.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143733_ld_h15_aa.png?lock=720x540
- Group: IN | Entertainment
- Stream: https://cdn.pishow.tv/ott/live/1039/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.667s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## SADA TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="SADATV.in@SD" tvg-name="SADA TV KBCT" tvg-logo="https://i.ibb.co/cXPzpGp/SADA-CHANNEL-HBN-global-Punjabi-Satellite-TV.png" group-title="IN | Entertainment",SADA TV KBCT
- tvg-name: SADA TV KBCT
- tvg-id: SADATV.in@SD
- Logo: https://i.ibb.co/cXPzpGp/SADA-CHANNEL-HBN-global-Punjabi-Satellite-TV.png
- Group: IN | Entertainment
- Stream: http://cdn12.henico.net:8080/live/sadatv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.113s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sana TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="SanaTV.in@SD" tvg-name="Sana TV KBCT" tvg-logo="https://i.imgur.com/CR7DGBv.png" group-title="IN | Entertainment",Sana TV KBCT
- tvg-name: Sana TV KBCT
- tvg-id: SanaTV.in@SD
- Logo: https://i.imgur.com/CR7DGBv.png
- Group: IN | Entertainment
- Stream: https://vglivessai.akamaized.net/us/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/b6d9e864-ec16-410a-804d-ccf8f720bfaa/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.315s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Shemaroo TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="ShemarooTV.in@SD" tvg-name="Shemaroo TV KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_SHEMAROO_TV/images/LOGO_HD/image.png" group-title="IN | Entertainment",Shemaroo TV KBCT
- tvg-name: Shemaroo TV KBCT
- tvg-id: ShemarooTV.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_SHEMAROO_TV/images/LOGO_HD/image.png
- Group: IN | Entertainment
- Stream: https://airtelapp.shemaroo.com/shemarootv/smil:shemarootvadp.smil/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.304s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Shemaroo Umang KBCT
- EXTINF: #EXTINF:-1 tvg-id="ShemarooUmang.in@SD" tvg-name="Shemaroo Umang KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143779_ld_h15_aa.png?lock=720x540" group-title="IN | Entertainment",Shemaroo Umang KBCT
- tvg-name: Shemaroo Umang KBCT
- tvg-id: ShemarooUmang.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143779_ld_h15_aa.png?lock=720x540
- Group: IN | Entertainment
- Stream: https://airtelapp.shemaroo.com/shemarooumang/smil:shemarooumangadp.smil/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.154s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sirippoli TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="SirippoliTV.in@SD" tvg-name="Sirippoli TV KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143791_ld_h9_aa.png?lock=720x540" group-title="IN | Entertainment",Sirippoli TV KBCT
- tvg-name: Sirippoli TV KBCT
- tvg-id: SirippoliTV.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143791_ld_h9_aa.png?lock=720x540
- Group: IN | Entertainment
- Stream: https://segment.yuppcdn.net/240122/siripoli/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.027s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## South Vision KBCT
- EXTINF: #EXTINF:-1 tvg-id="SouthVision.in@SD" tvg-name="South Vision KBCT" tvg-logo="https://play-lh.googleusercontent.com/R8Z8juih4xjZthHZeKnFqJTLFmf-GZfRLvcVHdeX7VNw568mvI6mES5LVbvTlPOSO8qoAjDE01fGy93XKkliyg=w512-h512" group-title="IN | Entertainment",South Vision KBCT
- tvg-name: South Vision KBCT
- tvg-id: SouthVision.in@SD
- Logo: https://play-lh.googleusercontent.com/R8Z8juih4xjZthHZeKnFqJTLFmf-GZfRLvcVHdeX7VNw568mvI6mES5LVbvTlPOSO8qoAjDE01fGy93XKkliyg=w512-h512
- Group: IN | Entertainment
- Stream: https://live.skystream.in/live/southvsnklm/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.29s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Spondon KBCT
- EXTINF: #EXTINF:-1 tvg-id="Spondon.in@SD" tvg-name="Spondon KBCT" tvg-logo="https://www.spondontv.com/wp-content/uploads/2025/10/cropped-SPONDON_Blue-Violet_1-copy-300x100.png" group-title="IN | Entertainment",Spondon KBCT
- tvg-name: Spondon KBCT
- tvg-id: Spondon.in@SD
- Logo: https://www.spondontv.com/wp-content/uploads/2025/10/cropped-SPONDON_Blue-Violet_1-copy-300x100.png
- Group: IN | Entertainment
- Stream: https://indianews-yupptv.vgcdn.net/vglive-sk-926943/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.701s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## SRK TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="SRKTV.in@SD" tvg-name="SRK TV KBCT" tvg-logo="https://asset.bioscopelive.com/uploads/images/2025/08/11/thumbnail_backgrounds_01b5b56aa2e80823f23cc9d708141d1a_goplay_srk_tv_landscape.jpg" group-title="IN | Entertainment",SRK TV KBCT
- tvg-name: SRK TV KBCT
- tvg-id: SRKTV.in@SD
- Logo: https://asset.bioscopelive.com/uploads/images/2025/08/11/thumbnail_backgrounds_01b5b56aa2e80823f23cc9d708141d1a_goplay_srk_tv_landscape.jpg
- Group: IN | Entertainment
- Stream: https://srknowapp.ncare.live/srktvhlswodrm/srktv.stream/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.939s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Star Maa HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="StarMaa.in@HD" tvg-name="Star Maa HD KBCT" tvg-logo="https://i.imgur.com/5c9PVS0.png" group-title="IN | Entertainment",Star Maa HD KBCT
- tvg-name: Star Maa HD KBCT
- tvg-id: StarMaa.in@HD
- Logo: https://i.imgur.com/5c9PVS0.png
- Group: IN | Entertainment
- Stream: https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starmaa1.smil/chunklist_b2628000.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.077s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Star Pravah HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="StarPravah.in@HD" tvg-name="Star Pravah HD KBCT" tvg-logo="https://i.imgur.com/ZT0u7AK.png" group-title="IN | Entertainment",Star Pravah HD KBCT
- tvg-name: Star Pravah HD KBCT
- tvg-id: StarPravah.in@HD
- Logo: https://i.imgur.com/ZT0u7AK.png
- Group: IN | Entertainment
- Stream: https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starpravah.smil/chunklist_b1928000.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.05s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Star Vijay UK KBCT
- EXTINF: #EXTINF:-1 tvg-id="StarVijay.in@UK" tvg-name="Star Vijay UK KBCT" tvg-logo="https://i.imgur.com/dZtJHAe.png" group-title="IN | Entertainment",Star Vijay UK KBCT
- tvg-name: Star Vijay UK KBCT
- tvg-id: StarVijay.in@UK
- Logo: https://i.imgur.com/dZtJHAe.png
- Group: IN | Entertainment
- Stream: https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starvijayuk.smil/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.023s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Studio Yuva KBCT
- EXTINF: #EXTINF:-1 tvg-id="StudioYuva.in@SD" tvg-name="Studio Yuva KBCT" tvg-logo="https://i.imgur.com/BOhgz2T.png" group-title="IN | Entertainment",Studio Yuva KBCT
- tvg-name: Studio Yuva KBCT
- tvg-id: StudioYuva.in@SD
- Logo: https://i.imgur.com/BOhgz2T.png
- Group: IN | Entertainment
- Stream: https://d2gvyg6lvauoko.cloudfront.net/230226/studioyuva/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b
- Tier: STRONG (3/3 passed)
- Average latency: 0.248s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Subin TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="SubinTV.in@SD" tvg-name="Subin TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/subintvtamil.png" group-title="IN | Entertainment",Subin TV KBCT
- tvg-name: Subin TV KBCT
- tvg-id: SubinTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/subintvtamil.png
- Group: IN | Entertainment
- Stream: https://stream.galaxyott.live/live/subintv/index.m3u8
- Tier: WEAK (2/3 passed)
- Average latency: 0.652s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Suriya TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="SuriyaTV.in@SD" tvg-name="Suriya TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/suryatvtamil.png" group-title="IN | Entertainment",Suriya TV KBCT
- tvg-name: Suriya TV KBCT
- tvg-id: SuriyaTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/suryatvtamil.png
- Group: IN | Entertainment
- Stream: https://stream.ottlive.co.in/suryatvtamil/index.m3u8
- Tier: UNCERTAIN (1/3 passed)
- Average latency: 0.03s
- Probe results: hls_manifest_child_and_segment_pass, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Swantham KBCT
- EXTINF: #EXTINF:-1 tvg-id="Swantham.in@SD" tvg-name="Swantham KBCT" tvg-logo="https://i.imgur.com/ye6v4GP.png" group-title="IN | Entertainment",Swantham KBCT
- tvg-name: Swantham KBCT
- tvg-id: Swantham.in@SD
- Logo: https://i.imgur.com/ye6v4GP.png
- Group: IN | Entertainment
- Stream: http://cloud.logichost.in:1935/SWANTHAM/live/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.673s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Swastik Stories KBCT
- EXTINF: #EXTINF:-1 tvg-id="SwastikStories.in@SD" tvg-name="Swastik Stories KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Swastik_Stories.png" group-title="IN | Entertainment",Swastik Stories KBCT
- tvg-name: Swastik Stories KBCT
- tvg-id: SwastikStories.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Swastik_Stories.png
- Group: IN | Entertainment
- Stream: https://amg14122-amg14122c1-amgplt0835.playout.now3.amagi.tv/playout/amg14122/amg14122c1/amgplt0835/amgplt0835.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.066s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Tarang TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="TarangTV.in@SD" tvg-name="Tarang TV KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143927_ld_h15_aa.png?lock=720x540" group-title="IN | Entertainment",Tarang TV KBCT
- tvg-name: Tarang TV KBCT
- tvg-id: TarangTV.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143927_ld_h15_aa.png?lock=720x540
- Group: IN | Entertainment
- Stream: https://livetv.tarangplus.in/tarangtv-origin/live/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.247s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Telugu One KBCT
- EXTINF: #EXTINF:-1 tvg-id="TeluguOne.in@HD" tvg-name="Telugu One KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/teluguone.png" group-title="IN | Entertainment",Telugu One KBCT
- tvg-name: Telugu One KBCT
- tvg-id: TeluguOne.in@HD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/teluguone.png
- Group: IN | Entertainment
- Stream: https://teluguone-yupptv.vgcdn.net/v1/019be9e3f04d1ea55784338b5c3e89/019be9e4474415fc60e93459e1e808/teluguone_2500k.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.224s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Unique TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="UniqueTV.in@SD" tvg-name="Unique TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Unique_Tv.png" group-title="IN | Entertainment",Unique TV KBCT
- tvg-name: Unique TV KBCT
- tvg-id: UniqueTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Unique_Tv.png
- Group: IN | Entertainment
- Stream: https://fta.ektv.in/live/688/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.705s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## UTV HD 24x7 KBCT
- EXTINF: #EXTINF:-1 tvg-id="UTVHD24x7.in@SD" tvg-name="UTV HD 24x7 KBCT" tvg-logo="https://i.ibb.co/BVR60w26/utv-hd-24x7.jpg" group-title="IN | Entertainment",UTV HD 24x7 KBCT
- tvg-name: UTV HD 24x7 KBCT
- tvg-id: UTVHD24x7.in@SD
- Logo: https://i.ibb.co/BVR60w26/utv-hd-24x7.jpg
- Group: IN | Entertainment
- Stream: https://em4qj6nedyvg-hls-live.wmncdn.net/utv/ab2de115318ae40bdd434e193a2f2e7f.sdp/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.327s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Vanitha TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="VanithaTV.in@SD" tvg-name="Vanitha TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Vanitha.png" group-title="IN | Entertainment",Vanitha TV KBCT
- tvg-name: Vanitha TV KBCT
- tvg-id: VanithaTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Vanitha.png
- Group: IN | Entertainment
- Stream: https://mumt01.tangotv.in/O5aw8Zn3VANITHA/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.797s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Vasanth TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="VasanthTV.in@SD" tvg-name="Vasanth TV KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s144068_ld_h15_aa.png?lock=720x540" group-title="IN | Entertainment",Vasanth TV KBCT
- tvg-name: Vasanth TV KBCT
- tvg-id: VasanthTV.in@SD
- Logo: https://dtil.tmsimg.com/assets/s144068_ld_h15_aa.png?lock=720x540
- Group: IN | Entertainment
- Stream: https://fta.ektv.in/live/228/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.783s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Vendhar TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="VendharTV.in@SD" tvg-name="Vendhar TV KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Vendhar_TV.png" group-title="IN | Entertainment",Vendhar TV KBCT
- tvg-name: Vendhar TV KBCT
- tvg-id: VendharTV.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Vendhar_TV.png
- Group: IN | Entertainment
- Stream: https://fta.ektv.in/live/223/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.701s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Wayanad Vision Movies KBCT
- EXTINF: #EXTINF:-1 tvg-id="WayanadVisionMovies.in@SD" tvg-name="Wayanad Vision Movies KBCT" tvg-logo="https://play-lh.googleusercontent.com/UxJ6sG6LdpaAXZOvR8EJyYa9PVx3gZWzetMe6MKHeguGSyyDHBDzKX5gN6Z75cQCni609w3YyuLSlE5qWPhG-Q" group-title="IN | Entertainment",Wayanad Vision Movies KBCT
- tvg-name: Wayanad Vision Movies KBCT
- tvg-id: WayanadVisionMovies.in@SD
- Logo: https://play-lh.googleusercontent.com/UxJ6sG6LdpaAXZOvR8EJyYa9PVx3gZWzetMe6MKHeguGSyyDHBDzKX5gN6Z75cQCni609w3YyuLSlE5qWPhG-Q
- Group: IN | Entertainment
- Stream: https://online.wayanadvision.in/hls/wvmovies.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.534s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Wayanad Vision Plus KBCT
- EXTINF: #EXTINF:-1 tvg-id="WayanadVisionPlus.in@SD" tvg-name="Wayanad Vision Plus KBCT" tvg-logo="https://i.ibb.co/zTZk83Z3/wayand-vision-plus.jpg" group-title="IN | Entertainment",Wayanad Vision Plus KBCT
- tvg-name: Wayanad Vision Plus KBCT
- tvg-id: WayanadVisionPlus.in@SD
- Logo: https://i.ibb.co/zTZk83Z3/wayand-vision-plus.jpg
- Group: IN | Entertainment
- Stream: https://online.wayanadvision.in/hls/streaming1.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.919s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee Kannada HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZeeKannada.in@HD" tvg-name="Zee Kannada HD KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ZEE_KANNADA_HD/images/LOGO_HD/LOGO_HD_image.png" group-title="IN | Entertainment",Zee Kannada HD KBCT
- tvg-name: Zee Kannada HD KBCT
- tvg-id: ZeeKannada.in@HD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ZEE_KANNADA_HD/images/LOGO_HD/LOGO_HD_image.png
- Group: IN | Entertainment
- Stream: https://yuppnimresmum.akamaized.net/28072023/smil:zeekannadahd.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b
- Tier: STRONG (3/3 passed)
- Average latency: 0.034s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee Marathi HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZeeMarathi.in@HD" tvg-name="Zee Marathi HD KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ZEE_MARATHI/images/LOGO_HD/LOGO_HD_image.png" group-title="IN | Entertainment",Zee Marathi HD KBCT
- tvg-name: Zee Marathi HD KBCT
- tvg-id: ZeeMarathi.in@HD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ZEE_MARATHI/images/LOGO_HD/LOGO_HD_image.png
- Group: IN | Entertainment
- Stream: https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/in/YuppTV/ZeeMarathiHD.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.056s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zingabad KBCT
- EXTINF: #EXTINF:-1 tvg-id="Zingabad.in@SD" tvg-name="Zingabad KBCT" tvg-logo="https://d229kpbsb5jevy.cloudfront.net/yupptvnew/content/common/logos/channel/logos/zingabad.png" group-title="IN | Entertainment",Zingabad KBCT
- tvg-name: Zingabad KBCT
- tvg-id: Zingabad.in@SD
- Logo: https://d229kpbsb5jevy.cloudfront.net/yupptvnew/content/common/logos/channel/logos/zingabad.png
- Group: IN | Entertainment
- Stream: https://stream.ottlive.co.in/zingabad/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.482s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zodiak TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZodiakTV.in@SD" tvg-name="Zodiak TV KBCT" tvg-logo="https://i.imgur.com/gE166hZ.jpeg" group-title="IN | Entertainment",Zodiak TV KBCT
- tvg-name: Zodiak TV KBCT
- tvg-id: ZodiakTV.in@SD
- Logo: https://i.imgur.com/gE166hZ.jpeg
- Group: IN | Entertainment
- Stream: https://ranacable.duckdns.org/ZodiakTv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.187s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## DD Sports KBCT
- EXTINF: #EXTINF:-1 tvg-id="DDSports.in@SD" tvg-name="DD Sports KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s158255_ld_h15_aa.png?lock=720x540" group-title="IN | Sports",DD Sports KBCT
- tvg-name: DD Sports KBCT
- tvg-id: DDSports.in@SD
- Logo: https://dtil.tmsimg.com/assets/s158255_ld_h15_aa.png?lock=720x540
- Group: IN | Sports
- Stream: https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/b17adfe543354fdd8d189b110617cddd/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.104s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Kabaddi 24x7 KBCT
- EXTINF: #EXTINF:-1 tvg-id="Kabaddi24x7.in@SD" tvg-name="Kabaddi 24x7 KBCT" tvg-logo="https://papaji.freetvindia.com/media/kabaddi_24x7.png" group-title="IN | Sports",Kabaddi 24x7 KBCT
- tvg-name: Kabaddi 24x7 KBCT
- tvg-id: Kabaddi24x7.in@SD
- Logo: https://papaji.freetvindia.com/media/kabaddi_24x7.png
- Group: IN | Sports
- Stream: https://samitaorigin.tangotv.in/KABADDI24X7/SAMITAORIGIN/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.814s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Pickleball Now KBCT
- EXTINF: #EXTINF:-1 tvg-id="PickleballNow.in@SD" tvg-name="Pickleball Now KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Pickleball_Now.png" group-title="IN | Sports",Pickleball Now KBCT
- tvg-name: Pickleball Now KBCT
- tvg-id: PickleballNow.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Pickleball_Now.png
- Group: IN | Sports
- Stream: https://distro-timesgroup.vgcdn.net/vglive-sk-843549/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.196s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Star Sports Khel KBCT
- EXTINF: #EXTINF:-1 tvg-id="StarSportsKhel.in@SD" tvg-name="Star Sports Khel KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_STAR_SPORTS_KHEL/images/LOGO_HD/LOGO_HD_image.png" group-title="IN | Sports",Star Sports Khel KBCT
- tvg-name: Star Sports Khel KBCT
- tvg-id: StarSportsKhel.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_STAR_SPORTS_KHEL/images/LOGO_HD/LOGO_HD_image.png
- Group: IN | Sports
- Stream: http://103.175.73.12:8080/live/151/151_0.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.462s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Colors Cineplex KBCT
- EXTINF: #EXTINF:-1 tvg-id="ColorsCineplex.in@SD" tvg-name="Colors Cineplex KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_COLORS_CINEPLEX/images/LOGO_HD/image.png" group-title="IN | Movies",Colors Cineplex KBCT
- tvg-name: Colors Cineplex KBCT
- tvg-id: ColorsCineplex.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_COLORS_CINEPLEX/images/LOGO_HD/image.png
- Group: IN | Movies
- Stream: https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/gb/YuppTV/ColorsCineplexUK.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.053s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sony Max KBCT
- EXTINF: #EXTINF:-1 tvg-id="SonyMax.in@SD" tvg-name="Sony Max KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s157590_ld_h15_aa.png?lock=720x540" group-title="IN | Movies",Sony Max KBCT
- tvg-name: Sony Max KBCT
- tvg-id: SonyMax.in@SD
- Logo: https://dtil.tmsimg.com/assets/s157590_ld_h15_aa.png?lock=720x540
- Group: IN | Movies
- Stream: https://drk6xq0vhn.gpcdn.net/hls/set_max_m4fb8dz2wp6kr9s_720/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.059s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## &TV International KBCT
- EXTINF: #EXTINF:-1 tvg-id="AndTV.in@International" tvg-name="&TV International KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_SYMANDTV/images/LOGO_HD/LOGO_HD_image.png" group-title="IN | Movies",&TV International KBCT
- tvg-name: &TV International KBCT
- tvg-id: AndTV.in@International
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_SYMANDTV/images/LOGO_HD/LOGO_HD_image.png
- Group: IN | Movies
- Stream: https://3f56f997.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/U2Ftc3VuZy1nYl9BbmRUVl9ITFM/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.07s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Alankar TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="AlankarTV.in@SD" tvg-name="Alankar TV KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ALANKAR/images/LOGO_HD/image.png" group-title="IN | Movies",Alankar TV KBCT
- tvg-name: Alankar TV KBCT
- tvg-id: AlankarTV.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ALANKAR/images/LOGO_HD/image.png
- Group: IN | Movies
- Stream: https://livetv.tarangplus.in/alankar-origin/live/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.228s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## All Time Movies KBCT
- EXTINF: #EXTINF:-1 tvg-id="AllTimeMovies.in@SD" tvg-name="All Time Movies KBCT" tvg-logo="https://yt3.googleusercontent.com/U4INXhwmEUOABHoemQBpI6C9t4jb9iBmDvZ3ZT3lAb9Au_jVl32NL8XDpy-9cBjRJ2LP69Ovzg=s900-c-k-c0x00ffffff-no-rj" group-title="IN | Movies",All Time Movies KBCT
- tvg-name: All Time Movies KBCT
- tvg-id: AllTimeMovies.in@SD
- Logo: https://yt3.googleusercontent.com/U4INXhwmEUOABHoemQBpI6C9t4jb9iBmDvZ3ZT3lAb9Au_jVl32NL8XDpy-9cBjRJ2LP69Ovzg=s900-c-k-c0x00ffffff-no-rj
- Group: IN | Movies
- Stream: https://fta.ektv.in/live/54/54_0.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.754s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Anmol Cinema KBCT
- EXTINF: #EXTINF:-1 tvg-id="AnmolCinema.in@SD" tvg-name="Anmol Cinema KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG00260YG8.png?lock=720x540" group-title="IN | Movies",Anmol Cinema KBCT
- tvg-name: Anmol Cinema KBCT
- tvg-id: AnmolCinema.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG00260YG8.png?lock=720x540
- Group: IN | Movies
- Stream: http://103.175.73.12:8080/live/271/271_0.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.466s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Anmol Cinema 2 KBCT
- EXTINF: #EXTINF:-1 tvg-id="AnmolCinema2.in@SD" tvg-name="Anmol Cinema 2 KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ZEE_ANMOL_CINEMA_2/images/LOGO_HD/LOGO_HD_image.png" group-title="IN | Movies",Anmol Cinema 2 KBCT
- tvg-name: Anmol Cinema 2 KBCT
- tvg-id: AnmolCinema2.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_ZEE_ANMOL_CINEMA_2/images/LOGO_HD/LOGO_HD_image.png
- Group: IN | Movies
- Stream: http://103.175.73.12:8080/live/257/257_0.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.463s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Asianet Movies KBCT
- EXTINF: #EXTINF:-1 tvg-id="AsianetMovies.in@SD" tvg-name="Asianet Movies KBCT" tvg-logo="https://i.imgur.com/cps67hs.png" group-title="IN | Movies",Asianet Movies KBCT
- tvg-name: Asianet Movies KBCT
- tvg-id: AsianetMovies.in@SD
- Logo: https://i.imgur.com/cps67hs.png
- Group: IN | Movies
- Stream: https://da86m1sqpm3o0.cloudfront.net/28072023/smil:asianetmovies.smil/chunklist_b1928000.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.072s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## B4U Bhojpuri KBCT
- EXTINF: #EXTINF:-1 tvg-id="B4UBhojpuri.in@SD" tvg-name="B4U Bhojpuri KBCT" tvg-logo="https://i.imgur.com/NwOQUDp.png" group-title="IN | Movies",B4U Bhojpuri KBCT
- tvg-name: B4U Bhojpuri KBCT
- tvg-id: B4UBhojpuri.in@SD
- Logo: https://i.imgur.com/NwOQUDp.png
- Group: IN | Movies
- Stream: https://p-tr1.planetcast.in/B4U_Bhojpuri/master.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## B4U Kadak KBCT
- EXTINF: #EXTINF:-1 tvg-id="B4UKadak.in@SD" tvg-name="B4U Kadak KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s142695_ld_h15_aa.png?lock=720x540" group-title="IN | Movies",B4U Kadak KBCT
- tvg-name: B4U Kadak KBCT
- tvg-id: B4UKadak.in@SD
- Logo: https://dtil.tmsimg.com/assets/s142695_ld_h15_aa.png?lock=720x540
- Group: IN | Movies
- Stream: https://cdn.pishow.tv/ott/live/227/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.726s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## B4U Movies KBCT
- EXTINF: #EXTINF:-1 tvg-id="B4UMovies.in@India" tvg-name="B4U Movies KBCT" tvg-logo="https://i.imgur.com/M9kMFJl.png" group-title="IN | Movies",B4U Movies KBCT
- tvg-name: B4U Movies KBCT
- tvg-id: B4UMovies.in@India
- Logo: https://i.imgur.com/M9kMFJl.png
- Group: IN | Movies
- Stream: https://cdn.pishow.tv/ott/live/419/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.698s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Bhojpuri Cinema KBCT
- EXTINF: #EXTINF:-1 tvg-id="BhojpuriCinema.in@SD" tvg-name="Bhojpuri Cinema KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_BHOJPURI_CINEMA/images/LOGO_HD/image.png" group-title="IN | Movies",Bhojpuri Cinema KBCT
- tvg-name: Bhojpuri Cinema KBCT
- tvg-id: BhojpuriCinema.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_BHOJPURI_CINEMA/images/LOGO_HD/image.png
- Group: IN | Movies
- Stream: https://amg01448-samsungin-enterr10bhojpuri-samsungin-ad-fv.amagi.tv/playlist/amg01448-samsungin-enterr10bhojpuri-samsungin/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.206s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Bollygold KBCT
- EXTINF: #EXTINF:-1 tvg-id="Bollygold.in@HD" tvg-name="Bollygold KBCT" tvg-logo="https://tvpnlogopus.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/IN4000600Q_20260805T003941SQUARE.png" group-title="IN | Movies",Bollygold KBCT
- tvg-name: Bollygold KBCT
- tvg-id: Bollygold.in@HD
- Logo: https://tvpnlogopus.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/IN4000600Q_20260805T003941SQUARE.png
- Group: IN | Movies
- Stream: https://jmp2.uk/stvp-IN4000600Q
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Epic Bhojpuri Digital KBCT
- EXTINF: #EXTINF:-1 tvg-id="EpicBhojpuri.in@Digital" tvg-name="Epic Bhojpuri Digital KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG0032BVJ8.png?lock=720x540" group-title="IN | Movies",Epic Bhojpuri Digital KBCT
- tvg-name: Epic Bhojpuri Digital KBCT
- tvg-id: EpicBhojpuri.in@Digital
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG0032BVJ8.png?lock=720x540
- Group: IN | Movies
- Stream: https://cc-8hy4a26pz2uos.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-8hy4a26pz2uos/playlist.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.516s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ETV Cinema HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="ETVCinema.in@HD" tvg-name="ETV Cinema HD KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143026_ld_h15_aa.png?lock=720x540" group-title="IN | Movies",ETV Cinema HD KBCT
- tvg-name: ETV Cinema HD KBCT
- tvg-id: ETVCinema.in@HD
- Logo: https://dtil.tmsimg.com/assets/s143026_ld_h15_aa.png?lock=720x540
- Group: IN | Movies
- Stream: https://d1z9okhs5q5o80.cloudfront.net/e8903f8e970841deb594cc7c7f11bc8a/etv6N316.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.21s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Goldmines KBCT
- EXTINF: #EXTINF:-1 tvg-id="Goldmines.in@SD" tvg-name="Goldmines KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_GOLDMINES/images/LOGO_HD/image.png" group-title="IN | Movies",Goldmines KBCT
- tvg-name: Goldmines KBCT
- tvg-id: Goldmines.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_GOLDMINES/images/LOGO_HD/image.png
- Group: IN | Movies
- Stream: https://mumt04.tangotv.in/m18aqlK4GOLDMINES/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.876s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Goldmines Action KBCT
- EXTINF: #EXTINF:-1 tvg-id="GoldminesAction.in@SD" tvg-name="Goldmines Action KBCT" tvg-logo="https://yt3.googleusercontent.com/_X6U6bMLF-pTu5wBMFwsSI6aubGrXk2B0kUKdGiLIMqFLyDIne4Ot4ro76BS1S8fX3pWcCwS=s900-c-k-c0x00ffffff-no-rj" group-title="IN | Movies",Goldmines Action KBCT
- tvg-name: Goldmines Action KBCT
- tvg-id: GoldminesAction.in@SD
- Logo: https://yt3.googleusercontent.com/_X6U6bMLF-pTu5wBMFwsSI6aubGrXk2B0kUKdGiLIMqFLyDIne4Ot4ro76BS1S8fX3pWcCwS=s900-c-k-c0x00ffffff-no-rj
- Group: IN | Movies
- Stream: https://fta.ektv.in/live/584/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.833s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Goldmines Movies KBCT
- EXTINF: #EXTINF:-1 tvg-id="GoldminesMovies.in@SD" tvg-name="Goldmines Movies KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s142881_ld_h15_aa.png?lock=720x540" group-title="IN | Movies",Goldmines Movies KBCT
- tvg-name: Goldmines Movies KBCT
- tvg-id: GoldminesMovies.in@SD
- Logo: https://dtil.tmsimg.com/assets/s142881_ld_h15_aa.png?lock=720x540
- Group: IN | Movies
- Stream: https://mumt04.tangotv.in/m18aqlK4GOLDMINEMOVIES/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.837s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Indywood TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="IndywoodTV.in@SD" tvg-name="Indywood TV KBCT" tvg-logo="https://i.ibb.co/jT3NCPp/logo-tv.png" group-title="IN | Movies",Indywood TV KBCT
- tvg-name: Indywood TV KBCT
- tvg-id: IndywoodTV.in@SD
- Logo: https://i.ibb.co/jT3NCPp/logo-tv.png
- Group: IN | Movies
- Stream: https://43wrzjnpqoxe-hls-live.wmncdn.net/indywood/indywoodtv/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.324s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Kairali We KBCT
- EXTINF: #EXTINF:-1 tvg-id="KairaliWe.in@SD" tvg-name="Kairali We KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_KAIRALI_WE/images/LOGO_HD/image.png" group-title="IN | Movies",Kairali We KBCT
- tvg-name: Kairali We KBCT
- tvg-id: KairaliWe.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_KAIRALI_WE/images/LOGO_HD/image.png
- Group: IN | Movies
- Stream: https://mumt01.tangotv.in/O5aw8Zn3WETV/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.873s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Maha Movie KBCT
- EXTINF: #EXTINF:-1 tvg-id="MahaMovie.in@SD" tvg-name="Maha Movie KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Maha_Movies.png" group-title="IN | Movies",Maha Movie KBCT
- tvg-name: Maha Movie KBCT
- tvg-id: MahaMovie.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Maha_Movies.png
- Group: IN | Movies
- Stream: https://fta.ektv.in/live/48/48_0.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.755s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Mahua Play KBCT
- EXTINF: #EXTINF:-1 tvg-id="MahuaPlay.in@SD" tvg-name="Mahua Play KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/Mahua_Play.png" group-title="IN | Movies",Mahua Play KBCT
- tvg-name: Mahua Play KBCT
- tvg-id: MahuaPlay.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/Mahua_Play.png
- Group: IN | Movies
- Stream: https://cdn.ottlive.co.in/mahuaplay/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.781s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Manoranjan Grand KBCT
- EXTINF: #EXTINF:-1 tvg-id="ManoranjanGrand.in@SD" tvg-name="Manoranjan Grand KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143302_ld_h15_aa.png?lock=720x540" group-title="IN | Movies",Manoranjan Grand KBCT
- tvg-name: Manoranjan Grand KBCT
- tvg-id: ManoranjanGrand.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143302_ld_h15_aa.png?lock=720x540
- Group: IN | Movies
- Stream: https://cdn.pishow.tv/ott/live/1011/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.663s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Manoranjan Movies KBCT
- EXTINF: #EXTINF:-1 tvg-id="ManoranjanMovies.in@SD" tvg-name="Manoranjan Movies KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143303_ld_h15_aa.png?lock=720x540" group-title="IN | Movies",Manoranjan Movies KBCT
- tvg-name: Manoranjan Movies KBCT
- tvg-id: ManoranjanMovies.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143303_ld_h15_aa.png?lock=720x540
- Group: IN | Movies
- Stream: https://fta.ektv.in/live/47/47_0.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.698s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## MH One Movies KBCT
- EXTINF: #EXTINF:-1 tvg-id="MHOneMovies.in@SD" tvg-name="MH One Movies KBCT" tvg-logo="" group-title="IN | Movies",MH One Movies KBCT
- tvg-name: MH One Movies KBCT
- tvg-id: MHOneMovies.in@SD
- Logo: not set
- Group: IN | Movies
- Stream: https://fta.ektv.in/live/639/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.675s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Movie Punjab KBCT
- EXTINF: #EXTINF:-1 tvg-id="MoviePunjab.in@SD" tvg-name="Movie Punjab KBCT" tvg-logo="https://papaji.freetvindia.com/media/900_FreeTV_Movie_punjab.png" group-title="IN | Movies",Movie Punjab KBCT
- tvg-name: Movie Punjab KBCT
- tvg-id: MoviePunjab.in@SD
- Logo: https://papaji.freetvindia.com/media/900_FreeTV_Movie_punjab.png
- Group: IN | Movies
- Stream: https://mumt01.tangotv.in/O5aw8Zn3MOVIEPUNJAB/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.88s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## NH BollyFlix KBCT
- EXTINF: #EXTINF:-1 tvg-id="NHBollyFlix.in@HD" tvg-name="NH BollyFlix KBCT" tvg-logo="https://i.ibb.co/yF9MPTDK/blyflx.png" group-title="IN | Movies",NH BollyFlix KBCT
- tvg-name: NH BollyFlix KBCT
- tvg-id: NHBollyFlix.in@HD
- Logo: https://i.ibb.co/yF9MPTDK/blyflx.png
- Group: IN | Movies
- Stream: https://jmp2.uk/stvp-IN46000140Q
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## NH Tamil Gold KBCT
- EXTINF: #EXTINF:-1 tvg-id="NHTamilGold.in@HD" tvg-name="NH Tamil Gold KBCT" tvg-logo="https://tvpnlogopus.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/IN400061DB_20260623T015348SQUARE.png" group-title="IN | Movies",NH Tamil Gold KBCT
- tvg-name: NH Tamil Gold KBCT
- tvg-id: NHTamilGold.in@HD
- Logo: https://tvpnlogopus.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/IN400061DB_20260623T015348SQUARE.png
- Group: IN | Movies
- Stream: https://d3arbp6l7f096k.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/pb-gv6wgpbb4mgwk/playlist.m3u8?ads.ads_cdn=cf&ads.app_domain=APP_DOMAIN&ads.cdn=cf
- Tier: STRONG (3/3 passed)
- Average latency: 0.753s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Oscar Movies Bhojpuri KBCT
- EXTINF: #EXTINF:-1 tvg-id="OscarMoviesBhojpuri.in@SD" tvg-name="Oscar Movies Bhojpuri KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143638_ld_h9_ab.png?lock=720x540" group-title="IN | Movies",Oscar Movies Bhojpuri KBCT
- tvg-name: Oscar Movies Bhojpuri KBCT
- tvg-id: OscarMoviesBhojpuri.in@SD
- Logo: https://dtil.tmsimg.com/assets/s143638_ld_h9_ab.png?lock=720x540
- Group: IN | Movies
- Stream: https://cdn.pishow.tv/ott/live/233/master.m3u8
- Tier: DEAD (0/3 passed)
- Average latency: 0.0s
- Probe results: http_404, http_404, http_404
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Pitaara KBCT
- EXTINF: #EXTINF:-1 tvg-id="Pitaara.in@SD" tvg-name="Pitaara KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PITAARA/images/LOGO_HD/image.png" group-title="IN | Movies",Pitaara KBCT
- tvg-name: Pitaara KBCT
- tvg-id: Pitaara.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PITAARA/images/LOGO_HD/image.png
- Group: IN | Movies
- Stream: https://d2lk5u59tns74c.cloudfront.net/out/v1/500a6b45f5ae41dda445d912b59eaa09/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.188s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Pocket Films KBCT
- EXTINF: #EXTINF:-1 tvg-id="PocketFilms.in@SD" tvg-name="Pocket Films KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/p_pktflm.png" group-title="IN | Movies",Pocket Films KBCT
- tvg-name: Pocket Films KBCT
- tvg-id: PocketFilms.in@SD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/p_pktflm.png
- Group: IN | Movies
- Stream: https://vglivessai.akamaized.net/sg/v1/manifest/611d79b11b77e2f571934fd80ca1413453772ac7/b8ada260-bb81-472b-b7c1-3a79213a84b8/e02a0ce5-6c42-4cca-bb53-e5cfecff74a9/0.m3u8
- Tier: UNCERTAIN (0/3 passed)
- Average latency: 0.0s
- Probe results: http_403, http_403, http_403
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / DO_NOT_APPROVE

## Public Movies KBCT
- EXTINF: #EXTINF:-1 tvg-id="PublicMovies.in@SD" tvg-name="Public Movies KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PUBLIC_MOVIES/images/LOGO_HD/image.png" group-title="IN | Movies",Public Movies KBCT
- tvg-name: Public Movies KBCT
- tvg-id: PublicMovies.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_PUBLIC_MOVIES/images/LOGO_HD/image.png
- Group: IN | Movies
- Stream: https://fta.ektv.in/live/239/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.81s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Punjabi Shorts KBCT
- EXTINF: #EXTINF:-1 tvg-id="PunjabiShorts.in@SD" tvg-name="Punjabi Shorts KBCT" tvg-logo="https://www.thegtcnetwork.com/punjabi-shorts.jpg" group-title="IN | Movies",Punjabi Shorts KBCT
- tvg-name: Punjabi Shorts KBCT
- tvg-id: PunjabiShorts.in@SD
- Logo: https://www.thegtcnetwork.com/punjabi-shorts.jpg
- Group: IN | Movies
- Stream: https://gtc.ottlive.co.in/punjabshort/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.755s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## R Plus Gold KBCT
- EXTINF: #EXTINF:-1 tvg-id="RPlusGold.in@SD" tvg-name="R Plus Gold KBCT" tvg-logo="https://i.imgur.com/dpI7XPC.png" group-title="IN | Movies",R Plus Gold KBCT
- tvg-name: R Plus Gold KBCT
- tvg-id: RPlusGold.in@SD
- Logo: https://i.imgur.com/dpI7XPC.png
- Group: IN | Movies
- Stream: https://stream.ottlive.co.in/rplusgold/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.251s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Raj Digital Plus KBCT
- EXTINF: #EXTINF:-1 tvg-id="RajDigitalPlus.in@SD" tvg-name="Raj Digital Plus KBCT" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_RAJ_DIGITAL_PLUS/images/LOGO_HD/image.png" group-title="IN | Movies",Raj Digital Plus KBCT
- tvg-name: Raj Digital Plus KBCT
- tvg-id: RajDigitalPlus.in@SD
- Logo: https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_RAJ_DIGITAL_PLUS/images/LOGO_HD/image.png
- Group: IN | Movies
- Stream: https://livestream.rajtv.tv/hlslive/Admin/px08241087/live/RajTV_Digital_plus/master_1.m3u8
- Tier: MEDIUM (3/3 passed)
- Average latency: 2.503s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Shemaroo Josh KBCT
- EXTINF: #EXTINF:-1 tvg-id="ShemarooJosh.in@SD" tvg-name="Shemaroo Josh KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG00297P3E.png?lock=720x540" group-title="IN | Movies",Shemaroo Josh KBCT
- tvg-name: Shemaroo Josh KBCT
- tvg-id: ShemarooJosh.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG00297P3E.png?lock=720x540
- Group: IN | Movies
- Stream: https://cdn.pishow.tv/ott/live/337/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.878s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Shubh Cinema TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="ShubhCinemaTV.in@SD" tvg-name="Shubh Cinema TV KBCT" tvg-logo="https://i.imgur.com/RQhorAG.png" group-title="IN | Movies",Shubh Cinema TV KBCT
- tvg-name: Shubh Cinema TV KBCT
- tvg-id: ShubhCinemaTV.in@SD
- Logo: https://i.imgur.com/RQhorAG.png
- Group: IN | Movies
- Stream: https://d393sxaxig6bax.cloudfront.net/out/v1/589cf2cf44bf42bb941e817a2240d62e/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.764s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Sonar Bangla KBCT
- EXTINF: #EXTINF:-1 tvg-id="SonarBangla.in@SD" tvg-name="Sonar Bangla KBCT" tvg-logo="https://papaji.freetvindia.com/media/1518_FreeTV_Sonar_Bangla.png" group-title="IN | Movies",Sonar Bangla KBCT
- tvg-name: Sonar Bangla KBCT
- tvg-id: SonarBangla.in@SD
- Logo: https://papaji.freetvindia.com/media/1518_FreeTV_Sonar_Bangla.png
- Group: IN | Movies
- Stream: https://samitaorigin.tangotv.in/SONARBANGLA/SAMITAORIGIN/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.792s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Soneri Cinema KBCT
- EXTINF: #EXTINF:-1 tvg-id="SoneriCinema.in@SD" tvg-name="Soneri Cinema KBCT" tvg-logo="https://papaji.freetvindia.com/media/1056_FreeTV_Soneri_Cinema.png" group-title="IN | Movies",Soneri Cinema KBCT
- tvg-name: Soneri Cinema KBCT
- tvg-id: SoneriCinema.in@SD
- Logo: https://papaji.freetvindia.com/media/1056_FreeTV_Soneri_Cinema.png
- Group: IN | Movies
- Stream: https://samitaorigin.tangotv.in/SONERICINEMA/SAMITAORIGIN/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.832s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## South Station KBCT
- EXTINF: #EXTINF:-1 tvg-id="SouthStation.in@HD" tvg-name="South Station KBCT" tvg-logo="https://tvpnlogopus.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/IN3800008CX_20260325T012316SQUARE.png" group-title="IN | Movies",South Station KBCT
- tvg-name: South Station KBCT
- tvg-id: SouthStation.in@HD
- Logo: https://tvpnlogopus.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/IN3800008CX_20260325T012316SQUARE.png
- Group: IN | Movies
- Stream: https://cc-yw7ztecy8do3q.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-yw7ztecy8do3q/SS_IN.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.593s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Star Maa Movies HD KBCT
- EXTINF: #EXTINF:-1 tvg-id="StarMaaMovies.in@HD" tvg-name="Star Maa Movies HD KBCT" tvg-logo="https://dtil.tmsimg.com/assets/s143826_ld_h15_aa.png?lock=720x540" group-title="IN | Movies",Star Maa Movies HD KBCT
- tvg-name: Star Maa Movies HD KBCT
- tvg-id: StarMaaMovies.in@HD
- Logo: https://dtil.tmsimg.com/assets/s143826_ld_h15_aa.png?lock=720x540
- Group: IN | Movies
- Stream: https://da86m1sqpm3o0.cloudfront.net/28072023/smil:maamovies.smil/chunklist_b2628000.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.049s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Studio One + KBCT
- EXTINF: #EXTINF:-1 tvg-id="StudioOnePlus.in@SD" tvg-name="Studio One + KBCT" tvg-logo="https://i.imgur.com/yOPB7JB.png" group-title="IN | Movies",Studio One + KBCT
- tvg-name: Studio One + KBCT
- tvg-id: StudioOnePlus.in@SD
- Logo: https://i.imgur.com/yOPB7JB.png
- Group: IN | Movies
- Stream: https://cdn.pishow.tv/ott/live/276/master.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.662s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Thalaa TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="ThalaaTV.in@HD" tvg-name="Thalaa TV KBCT" tvg-logo="https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/thalaa-tv.png" group-title="IN | Movies",Thalaa TV KBCT
- tvg-name: Thalaa TV KBCT
- tvg-id: ThalaaTV.in@HD
- Logo: https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/thalaa-tv.png
- Group: IN | Movies
- Stream: https://streams2.sofast.tv/ptnr-khabriya/title-THALAA-TV-TAM_Khabriya/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/c9d5c8a0-8c52-47bc-954d-e64a11314de2/manifest.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.286s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## The Movie Club +2 KBCT
- EXTINF: #EXTINF:-1 tvg-id="TheMovieClub.in@Plus2" tvg-name="The Movie Club +2 KBCT" tvg-logo="https://tvpnlogopus.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/IN40000100Y_20260204T004058SQUARE.png" group-title="IN | Movies",The Movie Club +2 KBCT
- tvg-name: The Movie Club +2 KBCT
- tvg-id: TheMovieClub.in@Plus2
- Logo: https://tvpnlogopus.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/IN40000100Y_20260204T004058SQUARE.png
- Group: IN | Movies
- Stream: https://d3gnyty2vddhsg.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/pb-ytipwjqub3kf8/TMC2_IN.m3u8?ads.ads_cdn=cf&ads.cdn=cf
- Tier: STRONG (3/3 passed)
- Average latency: 0.805s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Tolly TV KBCT
- EXTINF: #EXTINF:-1 tvg-id="TollyTV.in@HD" tvg-name="Tolly TV KBCT" tvg-logo="https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/aumnrs.png" group-title="IN | Movies",Tolly TV KBCT
- tvg-name: Tolly TV KBCT
- tvg-id: TollyTV.in@HD
- Logo: https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/aumnrs.png
- Group: IN | Movies
- Stream: https://streams2.sofast.tv/ptnr-khabriya/title-TOLLY-TV-TEL_Khabriya/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/9bb55dff-7a74-43aa-bcf7-ea537e8b9e92/manifest.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.425s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## ZB Cinema KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZBCinema.in@HD" tvg-name="ZB Cinema KBCT" tvg-logo="https://jiotvimages.cdn.jio.com/dare_images/images/ZBCINEMA.png" group-title="IN | Movies",ZB Cinema KBCT
- tvg-name: ZB Cinema KBCT
- tvg-id: ZBCinema.in@HD
- Logo: https://jiotvimages.cdn.jio.com/dare_images/images/ZBCINEMA.png
- Group: IN | Movies
- Stream: https://server.zillarbarta.com/ZBCINEMA/index.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 1.101s
- Probe results: hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass, hls_manifest_child_and_segment_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

## Zee Action KBCT
- EXTINF: #EXTINF:-1 tvg-id="ZeeAction.in@SD" tvg-name="Zee Action KBCT" tvg-logo="https://dtil.tmsimg.com/assets/GNLZZGG0022K5ZV.png?lock=720x540" group-title="IN | Movies",Zee Action KBCT
- tvg-name: Zee Action KBCT
- tvg-id: ZeeAction.in@SD
- Logo: https://dtil.tmsimg.com/assets/GNLZZGG0022K5ZV.png?lock=720x540
- Group: IN | Movies
- Stream: http://103.175.73.12:8080/live/270/270_0.m3u8
- Tier: STRONG (3/3 passed)
- Average latency: 0.464s
- Probe results: hls_manifest_and_child_pass, hls_manifest_and_child_pass, hls_manifest_and_child_pass
- Global access: GLOBAL_ACCESS_UNVERIFIED
- Country classification: Unclassified / LOW / insufficient_country_metadata
- Repository/license: Mrbotrx/BDXI_KB / MIT
- Playlist: https://github.com/Mrbotrx/BDXI_KB/blob/main/KBC/KBC_playlist.m3u
- Rights/review: PENDING_REVIEW / PENDING_MANUAL_REVIEW

