import unittest
from adult_playlist_guard import sanitize_playlist_text

class AdultPlaylistGuardTests(unittest.TestCase):
    def test_adult_entry_is_removed_and_url_is_not_copied(self):
        source = "#EXTM3U\n#EXTINF:-1 group-title=\"Adult\",Example TV\nhttps://stream.example/live.m3u8?token=secret\n#EXTINF:-1 group-title=\"News\",BBC News\nhttps://news.example/live.m3u8\n"
        safe, quarantine, count = sanitize_playlist_text(source)
        self.assertEqual(count, 1)
        self.assertNotIn("Example TV", safe)
        self.assertIn("BBC News", safe)
        self.assertNotIn("token=secret", quarantine)
        self.assertNotIn("https://stream.example", quarantine)

    def test_adult_swim_is_not_false_positive(self):
        source = '#EXTM3U\n#EXTINF:-1 group-title="Entertainment",Adult Swim\nhttps://example.org/live.m3u8\n'
        safe, quarantine, count = sanitize_playlist_text(source)
        self.assertEqual(count, 0)
        self.assertIn("Adult Swim", safe)
        self.assertEqual(quarantine, "")

    def test_obfuscated_adult_label_is_blocked(self):
        source = "#EXTM3U\n#EXTINF:-1 group-title=\"Entertainment\",P.O.R.N Channel\nhttps://example.org/live.m3u8\n"
        safe, quarantine, count = sanitize_playlist_text(source)
        self.assertEqual(count, 1)
        self.assertNotIn("P.O.R.N", safe)
        self.assertIn("content_safety", quarantine)

    def test_encoded_url_keyword_is_blocked(self):
        source = "#EXTM3U\n#EXTINF:-1,Movie Channel\nhttps://example.org/live?category=%78%78%78\n"
        safe, quarantine, count = sanitize_playlist_text(source)
        self.assertEqual(count, 1)
        self.assertNotIn("Movie Channel", safe)


    def test_explicit_sexual_content_titles_are_quarantined(self):
        source = (
            "#EXTM3U\n"
            "#EXTINF:-1 group-title=\"Entertainment\",Beautiful Sexy Bengali Gf Blowjob\n"
            "https://example.org/a.m3u8\n"
            "#EXTINF:-1 group-title=\"Entertainment\",Hot Desi Girl Shows Her Nude Body\n"
            "https://example.org/b.m3u8\n"
            "#EXTINF:-1 group-title=\"Entertainment\",Horny Wife Fingering\n"
            "https://example.org/c.m3u8\n"
        )
        safe, quarantine, count = sanitize_playlist_text(source)
        self.assertEqual(count, 3)
        self.assertNotIn("Blowjob", safe)
        self.assertNotIn("Nude Body", safe)
        self.assertNotIn("Fingering", safe)
        self.assertIn("content_safety", quarantine)

    def test_brothalovers_brand_variants_are_quarantined(self):
        source = (
            "#EXTM3U\n"
            "#EXTINF:-1 group-title=\"Blovers\",BrothaLovers HD\n"
            "https://example.org/adult/live.m3u8?token=secret\n"
            "#EXTINF:-1 group-title=\"Blovers\",Brothalovers HD\n"
            "https://example.org/adult/other.m3u8\n"
            "#EXTINF:-1 group-title=\"News\",BBC News\n"
            "https://news.example/live.m3u8\n"
        )
        safe, quarantine, count = sanitize_playlist_text(source)
        self.assertEqual(count, 2)
        self.assertNotIn("BrothaLovers", safe)
        self.assertNotIn("Brothalovers", safe)
        self.assertIn("BBC News", safe)
        self.assertIn("BrothaLovers", quarantine)
        self.assertIn("Brothalovers", quarantine)
        self.assertNotIn("token=secret", quarantine)

    def test_mainstream_hot_titles_are_not_false_positive(self):
        source = (
            "#EXTM3U\n"
            "#EXTINF:-1 group-title=\"Entertainment\",Hot Ones\n"
            "https://example.org/a.m3u8\n"
            "#EXTINF:-1 group-title=\"Kids\",Hot Wheels Action\n"
            "https://example.org/b.m3u8\n"
        )
        safe, quarantine, count = sanitize_playlist_text(source)
        self.assertEqual(count, 0)
        self.assertIn("Hot Ones", safe)
        self.assertIn("Hot Wheels Action", safe)
        self.assertEqual(quarantine, "")

if __name__ == "__main__":
    unittest.main()
