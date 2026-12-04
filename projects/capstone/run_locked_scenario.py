"""Reproduce the published 5% to 10% capstone changed-input exercise."""
import hashlib
import json

from analysis import ROOT, evaluate

PREDICTION_COMMIT = "22bee2900531c1d0384e208f155d73e4bf176646"


def main():
    baseline = evaluate(loss_budget=.05, evidence_accepted=False)
    changed = evaluate(loss_budget=.10, evidence_accepted=False)
    sources = ("analysis.py", "vendor/valuation.py", "vendor/portfolio.py",
               "data/valuation-inputs.json", "data/portfolio-estimates.json",
               "docs/locked-prediction.md")
    print(json.dumps({
        "prediction_commit": PREDICTION_COMMIT,
        "changed_input": "NVDA-only stress loss limit as fraction of portfolio value",
        "source_sha256": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in sources},
        "baseline": baseline,
        "changed": changed,
    }, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
