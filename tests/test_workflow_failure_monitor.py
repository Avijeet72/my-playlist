#!/usr/bin/env python3
"""Unit tests for the GitHub Actions reliability monitor."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts"))
import reliability_monitor as monitor


class WorkflowMonitorTests(unittest.TestCase):
    def test_latest_run_is_selected_once_per_watched_workflow(self):
        runs = [
            {"name": "PlayON Auto Playlist Updater", "id": 12, "status": "in_progress"},
            {"name": "PlayON Auto Playlist Updater", "id": 11, "status": "completed",
             "conclusion": "failure"},
            {"name": "PlayON All-Source Speed Tier Analyzer", "id": 21,
             "status": "completed", "conclusion": "success"},
            {"name": "Unrelated workflow", "id": 31, "status": "completed",
             "conclusion": "failure"},
        ]
        latest = monitor.latest_watched_runs(runs)
        self.assertEqual(latest["PlayON Auto Playlist Updater"]["id"], 12)
        self.assertEqual(latest["PlayON All-Source Speed Tier Analyzer"]["id"], 21)
        self.assertNotIn("Unrelated workflow", latest)


if __name__ == "__main__":
    unittest.main()
