#!/usr/bin/env python3
"""Deterministic tests for PlayON primary override ordering."""
import unittest
import build_playon_master as builder


class PrimaryOverrideTests(unittest.TestCase):
    def test_channel_aliases_share_one_key(self):
        self.assertEqual(builder.canonical_channel_name("Ekattor HD"), "ekattortv")
        self.assertEqual(builder.canonical_channel_name("Ekattor TV"), "ekattortv")
        self.assertEqual(builder.canonical_channel_name("Maasranga TV"), "maasranga")
        self.assertEqual(builder.canonical_channel_name("Maasranga"), "maasranga")
        self.assertEqual(builder.canonical_channel_name("Channel 9 HD"), "channel9")
        self.assertEqual(builder.canonical_channel_name("Channel 9"), "channel9")

    def test_pinned_primary_stays_first_even_when_backup_is_stronger(self):
        results = [
            {"server": "Fast backup", "url": "https://backup.invalid/live.m3u8",
             "tier": "STRONG", "median_ms": 100, "pinned_primary": False},
            {"server": "AynaOTT", "url": "https://primary.invalid/live.m3u8",
             "tier": "MEDIUM", "median_ms": 900, "pinned_primary": True},
        ]
        _, selected = builder.rank_and_select_sources(results)
        self.assertEqual(selected[0]["server"], "AynaOTT")
        self.assertEqual(selected[1]["server"], "Fast backup")

    def test_confirmed_dead_pin_falls_back(self):
        results = [
            {"server": "AynaOTT", "url": "https://primary.invalid/live.m3u8",
             "tier": "DEAD", "median_ms": None, "pinned_primary": True},
            {"server": "Backup", "url": "https://backup.invalid/live.m3u8",
             "tier": "STRONG", "median_ms": 100, "pinned_primary": False},
        ]
        _, selected = builder.rank_and_select_sources(results)
        self.assertEqual(selected[0]["server"], "Backup")


if __name__ == "__main__":
    unittest.main()
