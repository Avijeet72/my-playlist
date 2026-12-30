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

if __name__ == "__main__":
    unittest.main()
