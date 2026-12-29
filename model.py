"""Stock-based HVCTS scenario engine; aggregate research only, never assessments."""
from __future__ import annotations

import math
from itertools import pairwise
from statistics import NormalDist

BANDS = dict(zip("ABCDEFGH", (
    (0, 40000), (40000, 52000), (52000, 68000), (68000, 88000),
    (88000, 120000), (120000, 160000), (160000, 320000), (320000, None),
), strict=True))
THRESHOLDS = (2_000_000, 2_500_000, 3_500_000, 5_000_000)
CHARGES = (0, 2500, 3500, 5000, 7500)
SCENARIOS = {
    "lower": (0.8, 3.0, 0.20),
    "central": (1.0, 2.0, 0.25),
    "upper": (1.2, 1.5, 0.35),
}
NORMAL = NormalDist()


def appreciation(local_1995, local_2026, bridge_1991, bridge_1995):
    """Chain local index growth to historic regional/national growth."""
    values = (local_1995, local_2026, bridge_1991, bridge_1995)
    if any(not math.isfinite(x) or x <= 0 for x in values):
        raise ValueError("Index observations must be finite and positive")
    return local_2026 / local_1995 * bridge_1995 / bridge_1991


def probabilities(band, multiplier, tail_shape=2.0, sigma=0.25, nodes=256):
    """Uniform bounded 1991 prior; Pareto H tail; independent lognormal residual.

    Deterministic midpoint quantile integration; sigma is an assumed log dispersion,
    not an empirically calibrated appraisal error. Probabilities sum to one.
    """
    if (not math.isfinite(multiplier) or multiplier <= 0 or
            not math.isfinite(tail_shape) or tail_shape <= 1 or
            not math.isfinite(sigma) or sigma < 0 or nodes < 32):
        raise ValueError("Invalid valuation assumptions")
    lo, hi = BANDS[band]
    sums = [0.0] * len(THRESHOLDS)
    for k in range(nodes):
        q = (k + 0.5) / nodes
        old = lo + q * (hi - lo) if hi is not None else lo / (1 - q)**(1/tail_shape)
        point = old * multiplier
        for j, threshold in enumerate(THRESHOLDS):
            sums[j] += (NORMAL.cdf(math.log(point / threshold) / sigma)
                        if sigma else float(point >= threshold))
    exceed = [s / nodes for s in sums]
    return [1 - exceed[0], *(a-b for a, b in pairwise(exceed)), exceed[-1]]


def stock_estimate(counts, multiplier, *, scale=1.0, tail_shape=2.0,
                   sigma=0.25, reviews_per_case=1.0, hours_per_review=1.5,
                   productive_hours=1200):
    """Expected counts and gross base charges, not actual liability or revenue."""
    if set(counts) != set(BANDS):
        raise ValueError("Exactly A-H required")
    if any(not math.isfinite(x) or x < 0 for x in
           (reviews_per_case, hours_per_review)) or productive_hours <= 0:
        raise ValueError("Invalid workload assumptions")
    by_band = {}
    totals = [0.0] * 5
    suppressed = []
    for band, count in counts.items():
        if count is None:
            suppressed.append(band)
            count = 2.5  # suppressed 1–4; midpoint only, retain flag
        if not math.isfinite(count) or count < 0:
            raise ValueError("Invalid stock count")
        p = probabilities(band, multiplier * scale, tail_shape, sigma)
        values = [count * x for x in p]
        by_band[band] = {"stock": count, "probabilities": p, "expected_counts": values}
        totals = [a+b for a,b in zip(totals, values, strict=True)]
    candidates = sum(totals[1:])
    gross = sum(n*c for n,c in zip(totals, CHARGES, strict=True))
    # Expected candidate caseload; broader non-candidate reviews not estimated.
    hours = candidates * reviews_per_case * hours_per_review
    return {"by_ct_band": by_band, "expected_hvcts_bands": totals[1:],
            "candidates": candidates, "gross_base_charge_gbp": gross,
            "review_hours": hours, "fte_years": hours/productive_hours,
            "suppressed_bands": suppressed}


def selection_sensitivity(transaction_share, relative_sale_odds):
    """Convert a transaction prevalence under assumed relative sale probability.

    ratio = P(sale|high)/P(sale|other); not identified from PPD alone.
    """
    if not 0 <= transaction_share <= 1 or relative_sale_odds <= 0:
        raise ValueError("Invalid share or relative sale probability")
    return transaction_share / (transaction_share +
                                relative_sale_odds * (1-transaction_share))
