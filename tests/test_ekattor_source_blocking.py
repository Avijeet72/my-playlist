import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "build_playon_master",
    ROOT / ".github" / "scripts" / "build_playon_master.py",
)
builder = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(builder)


class EkattorSourceBlockingTests(unittest.TestCase):
    def setUp(self):
        self.overrides = {
            "ekattortv": {
                "blocked_server_terms": ["Akash Go", "AkashGo"],
                "blocked_url_domains": ["gpcdn.net"],
                "blocked_url_contains": [
                    "nkafmbewiff.gpcdn.net/tile_1/master.m3u8"
                ],
            }
        }

    def test_akash_go_server_label_is_blocked(self):
        source = {
            "server": "Akash Go Main",
            "url": "https://example.net/live/ekattor.m3u8",
        }
        self.assertTrue(
            builder.source_is_blocked("ekattortv", source, self.overrides)
        )

    def test_akash_go_domain_is_blocked(self):
        source = {
            "server": "Other Provider",
            "url": "https://cdn.gpcdn.net/live/ekattor/index.m3u8",
        }
        self.assertTrue(
            builder.source_is_blocked("ekattortv", source, self.overrides)
        )

    def test_confirmed_akash_go_url_is_blocked(self):
        source = {
            "server": "Unknown",
            "url": "https://nkafmbewiff.gpcdn.net/tile_1/master.m3u8",
        }
        self.assertTrue(
            builder.source_is_blocked("ekattortv", source, self.overrides)
        )

    def test_aynaott_source_is_not_blocked(self):
        source = {
            "server": "AynaOTT",
            "url": "https://tvsen6.aynaott.com/ekattor/index.m3u8",
        }
        self.assertFalse(
            builder.source_is_blocked("ekattortv", source, self.overrides)
        )

    def test_block_is_channel_specific(self):
        source = {
            "server": "Akash Go",
            "url": "https://cdn.gpcdn.net/live/another-channel/index.m3u8",
        }
        self.assertFalse(
            builder.source_is_blocked("jamuna", source, self.overrides)
        )

    def test_ekattor_hd_alias_uses_same_block_policy(self):
        key = builder.canonical_channel_name("Ekattor HD")
        self.assertEqual(key, "ekattortv")
        source = {
            "server": "AkashGo",
            "url": "https://example.net/stream.m3u8",
        }
        self.assertTrue(
            builder.source_is_blocked(key, source, self.overrides)
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
