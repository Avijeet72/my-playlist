#!/usr/bin/env python3
"""Regression tests for the four-channel AynaOTT primary override."""
import unittest
import build_playon_master as builder


class PrimaryOverrideTests(unittest.TestCase):
    def test_only_four_channel_names_are_canonicalized(self):
        self.assertEqual(builder.channel_key({"tvg-name": "Ekattor HD"}), "ekattortv")
        self.assertEqual(builder.channel_key({"tvg-name": "Ekattor TV"}), "ekattortv")
        self.assertEqual(builder.channel_key({"tvg-name": "Maasranga TV"}), "maasranga")
        self.assertEqual(builder.channel_key({"tvg-name": "Channel I"}), "channeli")
        self.assertEqual(builder.channel_key({"tvg-name": "Channel 9 HD"}), "channel9")
        self.assertEqual(builder.channel_key({"tvg-name": "Jamuna"}), "jamuna")

    def test_pinned_primary_is_first_and_existing_sources_remain_backups(self):
        results = [
            {"server": "Existing backup 1", "url": "https://backup1.invalid/live.m3u8",
             "tier": "STRONG", "median_ms": 100, "successes": 3, "pinned_primary": False},
            {"server": "AynaOTT", "url": "https://primary.invalid/live.m3u8",
             "tier": "MEDIUM", "median_ms": 900, "successes": 2, "pinned_primary": True},
            {"server": "Existing backup 2", "url": "https://backup2.invalid/live.m3u8",
             "tier": "STRONG", "median_ms": 200, "successes": 3, "pinned_primary": False},
        ]
        _, selected = builder.rank_and_select_sources(results)
        self.assertEqual(selected[0]["server"], "AynaOTT")
        self.assertEqual({x["server"] for x in selected[1:]},
                         {"Existing backup 1", "Existing backup 2"})

    def test_pin_falls_back_only_when_confirmed_dead(self):
        dead_pin = {"server": "AynaOTT", "url": "https://primary.invalid/live.m3u8",
                    "tier": "DEAD", "median_ms": None, "successes": 0, "pinned_primary": True}
        backup = {"server": "Existing backup", "url": "https://backup.invalid/live.m3u8",
                  "tier": "STRONG", "median_ms": 100, "successes": 3, "pinned_primary": False}
        _, selected = builder.rank_and_select_sources([dead_pin, backup])
        self.assertEqual(selected[0]["server"], "Existing backup")

    def test_uncertain_pin_still_stays_first(self):
        pin = {"server": "AynaOTT", "url": "https://primary.invalid/live.m3u8",
               "tier": "UNCERTAIN", "median_ms": None, "successes": 0, "pinned_primary": True}
        backup = {"server": "Existing backup", "url": "https://backup.invalid/live.m3u8",
                  "tier": "STRONG", "median_ms": 100, "successes": 3, "pinned_primary": False}
        _, selected = builder.rank_and_select_sources([backup, pin])
        self.assertEqual(selected[0]["server"], "AynaOTT")


if __name__ == "__main__":
    unittest.main()
