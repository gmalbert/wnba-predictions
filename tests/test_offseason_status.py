import json
import tempfile
import unittest
from pathlib import Path

from scripts.publish_offseason_status import publish_offseason_status


class OffseasonStatusTests(unittest.TestCase):
    def test_replaces_old_predictions_with_fresh_empty_status(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "predictions.json"
            path.write_text(json.dumps({"games": [{"game_date": "2026-08-26"}]}))
            payload = publish_offseason_status(path)
            stored = json.loads(path.read_text())

        self.assertEqual(payload, stored)
        self.assertEqual(stored["schema_version"], 1)
        self.assertEqual(stored["league_key"], "wnba")
        self.assertEqual(stored["status"], "off_season")
        self.assertEqual(stored["games"], [])
        self.assertTrue(stored["generated_at"].endswith("Z"))


if __name__ == "__main__":
    unittest.main()
