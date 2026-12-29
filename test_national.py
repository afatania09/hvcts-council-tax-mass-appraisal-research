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

    def test_charge_band_reconciliation(self):
        for name, bands in self.summary["charge_bands"].items():
            self.assertEqual([b["annual_charge_gbp"] for b in bands], [2500, 3500, 5000, 7500])
            self.assertEqual(bands[-1]["upper_gbp"], None)
            self.assertAlmostEqual(sum(b["expected_dwellings"] for b in bands),
                                   self.summary["scenarios"][name]["candidates"], places=6)
            self.assertAlmostEqual(sum(b["gross_base_charge_gbp"] for b in bands),
                                   self.summary["scenarios"][name]["gross_base_charge_gbp"], places=4)
            for row in self.rows:
                if row["status"] == "missing_hpi":
                    self.assertNotIn(f"{name}_hvcts_5m_plus_count", row)
                    continue
                self.assertAlmostEqual(sum(row[f"{name}_hvcts_{b['band']}_count"] for b in bands),
                                       row[f"{name}_candidates"], delta=.003)
                self.assertAlmostEqual(sum(row[f"{name}_hvcts_{b['band']}_gross_gbp"] for b in bands),
                                       row[f"{name}_gross_gbp"], delta=.003)
                for band in bands:
                    count = row[f"{name}_hvcts_{band['band']}_count"]
                    charge = row[f"{name}_hvcts_{band['band']}_gross_gbp"]
                    self.assertGreaterEqual(count, 0)
                    self.assertAlmostEqual(count*band["annual_charge_gbp"], charge, delta=4)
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
