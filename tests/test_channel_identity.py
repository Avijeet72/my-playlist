import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

all_servers = load_module("all_servers_master", ".github/scripts/all_servers_master.py")
builder = load_module("build_playon_master", ".github/scripts/build_playon_master.py")

class ChannelIdentityTests(unittest.TestCase):
    def test_quality_and_broadcast_suffixes_collapse(self):
        variants = [
            "Ekattor", "Ekattor TV", "Ekattor HD", "Ekattor SD",
            "Ekattor TV HD Live", "Ekattor HD Live",
        ]
        self.assertEqual({all_servers.canonical_channel_name(x) for x in variants}, {"ekattortv"})
        self.assertEqual({builder.canonical_channel_name(x) for x in variants}, {"ekattortv"})

    def test_channel_i_variants_collapse(self):
        variants = ["Channel I", "Channel I HD", "Channel I SD", "Channel I HD Live"]
        self.assertEqual({all_servers.canonical_channel_name(x) for x in variants}, {"channeli"})
        self.assertEqual({builder.canonical_channel_name(x) for x in variants}, {"channeli"})

    def test_ampersand_tv_variants_collapse(self):
        variants = ["& TV", "&TV", "& TV HD", "&TV SD", "& TV HD Live"]
        self.assertEqual({all_servers.canonical_channel_name(x) for x in variants}, {"andtv"})
        self.assertEqual({builder.canonical_channel_name(x) for x in variants}, {"andtv"})

    def test_other_channel_variants_collapse(self):
        cases = [
            ("Maasranga", "Maasranga TV", "Maasranga HD"),
            ("Global TV", "Global TV HD"),
            ("Nexus TV", "Nexus TV HD"),
            ("Mohona TV", "Mohona TV SD"),
            ("Channel 9", "Channel 9 HD"),
        ]
        for variants in cases:
            expected = all_servers.canonical_channel_name(variants[0])
            self.assertEqual({all_servers.canonical_channel_name(x) for x in variants}, {expected})
            self.assertEqual({builder.canonical_channel_name(x) for x in variants}, {expected})

    def test_tv_is_preserved_for_unlisted_channel_names(self):
        for module in (all_servers, builder):
            self.assertEqual(module.canonical_channel_name("Discovery TV"), "discoverytv")
            self.assertEqual(module.canonical_channel_name("Discovery TV HD"), "discoverytv")
            self.assertNotEqual(module.canonical_channel_name("Discovery TV"),
                                module.canonical_channel_name("Discovery"))

    def test_maasranga_tv_variants_collapse(self):
        variants = ["Maasranga", "Maasranga TV", "Maasranga HD", "Maasranga TV HD"]
        for module in (all_servers, builder):
            self.assertEqual({module.canonical_channel_name(x) for x in variants}, {"maasranga"})

    def test_distinct_channels_stay_distinct(self):
        self.assertNotEqual(all_servers.canonical_channel_name("Channel 24"),
                            all_servers.canonical_channel_name("Channel 9"))
        self.assertNotEqual(builder.canonical_channel_name("Jamuna"),
                            builder.canonical_channel_name("Channel I"))

    def test_display_name_wins_over_provider_tvg_name(self):
        row = {"name": "Channel I HD", "tvg_name": "Provider Channel 99", "url": "https://example.com/a.m3u8"}
        self.assertEqual(all_servers.channel_key(row), "name:channeli")
        meta = {"display": "Channel I HD", "tvg-name": "Provider Channel 99"}
        self.assertEqual(builder.channel_key(meta), "channeli")

if __name__ == "__main__":
    unittest.main(verbosity=2)

# Validation is also run on the synchronized PR head.
