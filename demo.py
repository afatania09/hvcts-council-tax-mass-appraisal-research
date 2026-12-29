"""Synthetic aggregate demonstration; not an assessment or a real authority."""
from model import SCENARIOS, appreciation, stock_estimate

COUNTS = dict(zip("ABCDEFGH", [2500, 4000, 6000, 9000, 6000, 3000, 2000, 500]))

if __name__ == "__main__":
    multiplier = appreciation(100, 520, 100, 115)
    print("Synthetic dwelling-stock scenario; no real property records")
    print(f"Illustrative HPI multiplier: {multiplier:.2f}x")
    for name, (scale, tail, sigma) in SCENARIOS.items():
        result = stock_estimate(COUNTS, multiplier, scale=scale, tail_shape=tail, sigma=sigma)
        print(f"{name:>7}: {result['candidates']:,.0f} expected candidates; "
              f"gross £{result['gross_base_charge_gbp']:,.0f}; "
              f"{result['fte_years']:.1f} candidate-only review FTE-years")
