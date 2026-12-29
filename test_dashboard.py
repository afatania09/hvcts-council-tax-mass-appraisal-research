"""Check dashboard build is deterministic and aggregate-only."""
import json
import re
import unittest
from pathlib import Path

from build_dashboard import build

ROOT = Path(__file__).resolve().parent


class TestDashboard(unittest.TestCase):
    def test_reproducible_release(self):
        html = build()
        self.assertEqual(html, (ROOT/"docs/index.html").read_text())
        data = json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>',
                                   html, re.S).group(1))
        self.assertEqual(len(data["rows"]), 296)
        self.assertNotIn("address", data["columns"])
        rows = [dict(zip(data["columns"], r, strict=True)) for r in data["rows"]]
        self.assertEqual(sum(r["published_stock"] for r in rows), 25945040)
        missing = [r for r in rows if r["status"] == "missing_hpi"]
        self.assertEqual(len(missing), 1)
        self.assertIsNone(missing[0]["central_candidates"])
        self.assertIn("Uncalibrated research scenarios", html)
        self.assertNotIn('<script src=', html)
