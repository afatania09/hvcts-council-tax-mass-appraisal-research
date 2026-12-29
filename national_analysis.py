"""Reproduce aggregate 2026 stock scenarios from pinned published inputs."""
import argparse
import csv
import json
import math
from pathlib import Path

from model import BANDS, SCENARIOS, THRESHOLDS, CHARGES, appreciation, stock_estimate

ROOT = Path(__file__).resolve().parent
HVCTS_KEYS = ("2_2_5m", "2_5_3_5m", "3_5_5m", "5m_plus")
STRESSES = {
    "central": (1., 2., .25),
    "appreciation_minus_20pct": (.8, 2., .25),
    "appreciation_plus_20pct": (1.2, 2., .25),
    "lighter_H_tail": (1., 3., .25),
    "heavier_H_tail": (1., 1.5, .25),
    "lower_dispersion": (1., 2., .2),
    "higher_dispersion": (1., 2., .35),
}


def run(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    seen = set()
    modelled_stock = published_stock = 0
    missing = []
    result_rows = []
    national = {name: {"candidates": 0., "gross_base_charge_gbp": 0.} for name in SCENARIOS}
    charge_bands = {name: [
        {"band": key, "lower_gbp": lo, "upper_gbp": hi,
         "annual_charge_gbp": charge, "expected_dwellings": 0.,
         "gross_base_charge_gbp": 0.}
        for key, lo, hi, charge in zip(HVCTS_KEYS, THRESHOLDS,
            (*THRESHOLDS[1:], None), CHARGES[1:], strict=True)]
        for name in SCENARIOS}
    stresses = {name: {"candidates": 0., "gross_base_charge_gbp": 0.} for name in STRESSES}
    for row in rows:
        code = row["code"]
        if code in seen:
            raise ValueError(f"Duplicate authority {code}")
        seen.add(code)
        stock = int(row["published_total"])
        if stock < 0:
            raise ValueError("Negative stock")
        published_stock += stock
        out = {"code": code, "name": row["name"], "published_stock": stock,
               "multiplier": row["multiplier"], "status": "uncalibrated_scenario"}
        if not row["multiplier"]:
            missing.append(code)
            out["status"] = "missing_hpi"
            result_rows.append(out)
            continue
        multiplier = appreciation(float(row["local_1995_01"]), float(row["local_2026_04"]),
                                   float(row["bridge_1991_04"]), float(row["bridge_1995_01"]))
        if not math.isclose(multiplier, float(row["multiplier"]), rel_tol=1e-10):
            raise ValueError(f"Index chain mismatch {code}")
        counts = {b: int(row[b]) if row[b] else None for b in BANDS}
        modelled_stock += stock
        for group, definitions in ((national, SCENARIOS), (stresses, STRESSES)):
            for name, (scale, tail, sigma) in definitions.items():
                v = stock_estimate(counts, multiplier, scale=scale, tail_shape=tail, sigma=sigma)
                for metric in group[name]:
                    group[name][metric] += v[metric]
                if group is national:
                    out[f"{name}_candidates"] = round(v["candidates"], 3)
                    out[f"{name}_gross_gbp"] = round(v["gross_base_charge_gbp"], 3)
                    for band, count in zip(charge_bands[name], v["expected_hvcts_bands"], strict=True):
                        gross = count * band["annual_charge_gbp"]
                        band["expected_dwellings"] += count
                        band["gross_base_charge_gbp"] += gross
                        out[f"{name}_hvcts_{band['band']}_count"] = round(count, 3)
                        out[f"{name}_hvcts_{band['band']}_gross_gbp"] = round(gross, 3)
                    if name == "central":
                        for b in BANDS:
                            out[f"candidate_ct_{b}"] = round(sum(v["by_ct_band"][b]["expected_counts"][1:]), 3)
        result_rows.append(out)
    summary = {"status": "uncalibrated_scenarios_not_liabilities_or_forecasts",
               "stock_date": "2026-03-31", "valuation_month": "2026-04",
               "published_stock": published_stock, "modelled_stock": modelled_stock,
               "authorities": len(seen), "excluded_codes": missing, "scenarios": national,
               "one_factor_stresses": stresses, "charge_bands": charge_bands,
               "workload_assumptions": {"recall": .9, "hours_per_case": 1.5, "productive_hours_per_fte_year": 1200}}
    c = national["central"]["candidates"]
    summary["workload_sensitivity"] = [
        {"assumed_fpr": fpr, "candidate_reviews": c*.9,
         "noncandidate_reviews": (modelled_stock-c)*fpr,
         "total_reviews": c*.9+(modelled_stock-c)*fpr,
         "fte_years": (c*.9+(modelled_stock-c)*fpr)*1.5/1200}
        for fpr in (.001, .005, .01, .02, .05)]
    summary["max_fpr_500_fte_years"] = (500*1200/1.5-c*.9)/(modelled_stock-c)
    return summary, result_rows


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", type=Path, default=ROOT/"data/official-stock-hpi.csv")
    p.add_argument("--output", type=Path, default=ROOT/"results")
    args = p.parse_args()
    summary, rows = run(args.input)
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output/"national-summary.json").write_text(json.dumps(summary, indent=2, allow_nan=False)+"\n")
    fields = ["code", "name", "published_stock", "multiplier", "status",
              *[f"{s}_{v}" for s in SCENARIOS for v in ("candidates", "gross_gbp")],
              *[f"candidate_ct_{b}" for b in BANDS],
              *[f"{s}_hvcts_{b}_{m}" for s in SCENARIOS for b in HVCTS_KEYS for m in ("count", "gross_gbp")]]
    with (args.output/"authority-scenarios.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
