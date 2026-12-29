"""Verify the public aggregate input and national scenario reproduction."""
import csv
import hashlib
import json
import unittest
from pathlib import Path

from national_analysis import run

ROOT = Path(__file__).resolve().parent


class TestNational(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.input = ROOT/"data/official-stock-hpi.csv"
        cls.summary, cls.rows = run(cls.input)

    def test_input_hash(self):
        manifest = json.loads((ROOT/"data/source-manifest.json").read_text())
        self.assertEqual(hashlib.sha256(self.input.read_bytes()).hexdigest(),
                         manifest["published_aggregate_sha256"])

    def test_published_and_modelled_coverage(self):
        self.assertEqual(self.summary["published_stock"], 25945040)
        self.assertEqual(self.summary["modelled_stock"], 25943870)
        self.assertEqual(self.summary["authorities"], 296)
        self.assertEqual(self.summary["excluded_codes"], ["E06000053"])
        self.assertEqual(sum(r["status"] == "missing_hpi" for r in self.rows), 1)

    def test_result_snapshot(self):
        expected = json.loads((ROOT/"results/national-summary.json").read_text())
        for name in expected["scenarios"]:
            for metric in expected["scenarios"][name]:
                self.assertAlmostEqual(self.summary["scenarios"][name][metric],
                                       expected["scenarios"][name][metric], places=4)
        self.assertAlmostEqual(self.summary["scenarios"]["central"]["candidates"], 223444, delta=.1)
        with (ROOT/"results/authority-scenarios.csv").open(newline="") as f:
            result = list(csv.DictReader(f))
        self.assertEqual(len(result), len(self.rows))
        self.assertEqual([r["code"] for r in result], [r["code"] for r in self.rows])
        self.assertEqual(result[[r["status"] for r in result].index("missing_hpi")]["central_candidates"], "")


if __name__ == "__main__":
    unittest.main()
