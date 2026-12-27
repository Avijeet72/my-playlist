#!/usr/bin/env python3
"""Tests for the analyzer candidate handoff into the all-server master."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts"))
import all_servers_master as master


class SpeedCandidateIntegrationTests(unittest.TestCase):
    def test_multiple_sources_keep_channel_metadata_and_provider_labels(self):
        playlist = """#EXTM3U
#EXTINF:-1 tvg-id="ekattor.bd" tvg-name="Ekattor TV" tvg-logo="https://logo.invalid/e.png" group-title="Bangladesh",Ekattor TV
#PLAYON-SOURCE-TIER:STRONG|success=3/3|median_ms=420
#PLAYON-SOURCE:AynaOTT|https://stream.invalid/ayna.m3u8
#PLAYON-SOURCE-TIER:MEDIUM|success=2/3|median_ms=1800
#PLAYON-SOURCE:Akash OTT|https://stream.invalid/akash.m3u8
"""
        rows = master.parse_speed_candidate(playlist, "Analyzer")
        self.assertEqual(len(rows), 2)
        self.assertEqual({row["name"] for row in rows}, {"Ekattor TV"})
        self.assertEqual([row["server"] for row in rows], ["AynaOTT", "Akash OTT"])
        self.assertEqual({row["tvg_id"] for row in rows}, {"ekattor.bd"})
        self.assertEqual({row["logo"] for row in rows}, {"https://logo.invalid/e.png"})

    def test_invalid_source_directives_are_ignored(self):
        playlist = """#EXTM3U
#EXTINF:-1 tvg-name="Jamuna",Jamuna
#PLAYON-SOURCE:Unknown|not-a-url
#PLAYON-SOURCE:MissingSeparator
"""
        self.assertEqual(master.parse_speed_candidate(playlist, "Analyzer"), [])

    def test_windows_line_endings_are_supported(self):
        playlist = (
            '#EXTM3U\r\n'
            '#EXTINF:-1 tvg-name="Channel 24",Channel 24\r\n'
            '#PLAYON-SOURCE:Test Server|https://stream.invalid/live.m3u8\r\n'
        )
        rows = master.parse_speed_candidate(playlist, "Analyzer")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["name"], "Channel 24")


if __name__ == "__main__":
    unittest.main()
