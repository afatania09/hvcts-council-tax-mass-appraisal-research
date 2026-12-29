"""Create a self-contained offline HTML dashboard from aggregate results."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def build():
    with (ROOT/"results/authority-scenarios.csv").open(newline="") as f:
        source = list(csv.DictReader(f))
    rows = []
    for item in source:
        row = {k: item[k] for k in ("code", "name", "status")}
        row["published_stock"] = int(item["published_stock"])
        for k, v in item.items():
            if k not in row:
                row[k] = float(v) if v else None
        rows.append(row)
    if len(rows) != len({r["code"] for r in rows}) or len(rows) != 296:
        raise ValueError("Unexpected authority coverage")
    summary = json.loads((ROOT/"results/national-summary.json").read_text())
    if sum(r["published_stock"] for r in rows) != summary["published_stock"]:
        raise ValueError("Published stock mismatch")
    covered = [r for r in rows if r["status"] != "missing_hpi"]
    if sum(r["published_stock"] for r in covered) != summary["modelled_stock"]:
        raise ValueError("Modelled stock mismatch")
    for name, v in summary["scenarios"].items():
        for column, value in (("candidates", v["candidates"]),
                              ("gross_gbp", v["gross_base_charge_gbp"])):
            if abs(sum(r[name+"_"+column] for r in covered)-value) > .2:
                raise ValueError(f"Scenario mismatch {name}/{column}")
    for name, bands in summary["charge_bands"].items():
        for band in bands:
            for suffix, metric in (("count", "expected_dwellings"),
                                   ("gross_gbp", "gross_base_charge_gbp")):
                key = f"{name}_hvcts_{band['band']}_{suffix}"
                if abs(sum(r[key] for r in covered) - band[metric]) > .2:
                    raise ValueError(f"Charge band mismatch: {key}")
                if any(r[key] is not None for r in rows if r["status"] == "missing_hpi"):
                    raise ValueError(f"Missing HPI populated: {key}")
    template = (ROOT/"dashboard/template.html").read_text()
    if template.count("@@DATA@@") != 1:
        raise ValueError("Missing or duplicate template token")
    columns = list(rows[0])
    encoded = json.dumps({"columns":columns, "rows":[[r[k] for k in columns] for r in rows]},
                         ensure_ascii=True, separators=(",", ":"), allow_nan=False)
    return template.replace("@@DATA@@", encoded.replace("<", "\\u003c"))


if __name__ == "__main__":
    (ROOT/"docs/index.html").write_text(build())
