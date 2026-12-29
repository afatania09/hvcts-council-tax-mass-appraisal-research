"""Standard-library regression tests using no real data."""
import unittest

from model import BANDS, SCENARIOS, appreciation, probabilities, selection_sensitivity, stock_estimate


class TestModel(unittest.TestCase):
    def test_probabilities(self):
        for band in BANDS:
            for scale, tail, sigma in SCENARIOS.values():
                p = probabilities(band, 6 * scale, tail, sigma)
                self.assertAlmostEqual(sum(p), 1)
                self.assertTrue(all(0 <= x <= 1 for x in p))

    def test_higher_growth_increases_candidates(self):
        counts = dict.fromkeys(BANDS, 100)
        low = stock_estimate(counts, 4)["candidates"]
        high = stock_estimate(counts, 8)["candidates"]
        self.assertGreater(high, low)

    def test_gross_and_workload(self):
        result = stock_estimate(dict.fromkeys(BANDS, 100), 6)
        self.assertAlmostEqual(result["gross_base_charge_gbp"], sum(
            n * charge for n, charge in zip(result["expected_hvcts_bands"], (2500, 3500, 5000, 7500))
        ))
        self.assertAlmostEqual(result["fte_years"], result["candidates"] * 1.5 / 1200)

    def test_chain_and_selection(self):
        self.assertAlmostEqual(appreciation(100, 500, 100, 120), 6)
        self.assertAlmostEqual(selection_sensitivity(.2, 1), .2)
        self.assertLess(selection_sensitivity(.2, 2), .2)
