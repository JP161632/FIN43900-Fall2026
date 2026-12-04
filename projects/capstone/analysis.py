"""Integrate the Project 1 DCF with Project 2's portfolio risk engine."""
import json
import math
from pathlib import Path

from vendor import portfolio, valuation

ROOT = Path(__file__).resolve().parent
LOSS_BUDGET = 0.05
NVDA_CAP = 0.25
HURDLE = 0.10
TICKERS = ("NVDA", "MSFT", "TSM", "QCOM")


def load_data(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8-sig"))


def downside_cap(price, bear_value, loss_budget):
    if not all(math.isfinite(v) for v in (price, bear_value, loss_budget)):
        raise ValueError("Stress inputs must be finite.")
    if price <= 0 or bear_value <= 0 or not 0 <= loss_budget <= 1:
        raise ValueError("Stress requires positive prices and a budget between 0% and 100%.")
    downside = max(0.0, 1 - bear_value / price)
    risk_cap = min(NVDA_CAP, loss_budget / downside) if downside else NVDA_CAP
    return downside, risk_cap


def allocations(sleeves, correlation, max_nvda):
    """Project 2's 5 percentage-point grid, with a ticker-specific admission limit."""
    covariance = portfolio.covariance_matrix(sleeves, correlation)

    def score(weights):
        return {
            "weights": weights,
            "annualized_sample_return": portfolio.expected_return(weights, sleeves),
            "annualized_volatility": portfolio.portfolio_volatility(weights, sleeves, covariance),
        }

    best = None
    for a in range(21):
        if a / 20 > max_nvda + 1e-12:
            break
        for b in range(21 - a):
            for c in range(21 - a - b):
                weights = dict(zip(TICKERS, (a / 20, b / 20, c / 20, (20 - a - b - c) / 20)))
                candidate = score(weights)
                if candidate["annualized_sample_return"] >= HURDLE and (
                    best is None or candidate["annualized_volatility"] < best["annualized_volatility"] - 1e-12
                ):
                    best = candidate
    return best, score(dict.fromkeys(TICKERS, 0.25))


def evaluate(*, price=None, loss_budget=LOSS_BUDGET, evidence_accepted=False):
    inputs = load_data("valuation-inputs.json")
    estimates = load_data("portfolio-estimates.json")
    as_of = inputs["identity"]["valuation_date"]
    if estimates["last_price_date"] > as_of:
        raise ValueError("Portfolio estimate contains observations beyond the valuation date.")
    if tuple(estimates["sleeves"]) != TICKERS:
        raise ValueError("Portfolio estimates must use the documented ticker order.")
    price = inputs["market"]["price"] if price is None else price
    cases = {case: valuation.valuation(inputs, case) for case in ("low", "base", "high")}
    bear = cases["low"]["per_share"]
    entry = cases["base"]["entry_ceiling"]
    downside, risk_cap = downside_cap(price, bear, loss_budget)
    value_pass = price <= entry
    max_nvda = risk_cap if value_pass and evidence_accepted else 0.0
    sleeves, correlation = estimates["sleeves"], estimates["correlation"]
    candidate, benchmark = allocations(sleeves, correlation, max_nvda)
    for allocation in (candidate, benchmark):
        if allocation is not None:
            allocation["nvda_stress_loss"] = allocation["weights"]["NVDA"] * downside
    weight = candidate["weights"]["NVDA"] if candidate else 0
    if not value_pass:
        action = "Defer NVDA paper admission"
    elif not evidence_accepted:
        action = "Defer pending filing evidence review"
    elif not weight:
        action = "Maintain zero NVDA weight"
    else:
        action = "Admit NVDA to paper portfolio"
    return {
        "as_of": as_of,
        "portfolio_observations": [estimates["first_price_date"], estimates["last_price_date"]],
        "portfolio_monthly_returns": estimates["months"],
        "price_usd_per_share": price,
        "valuation_usd_per_share": {case: result["per_share"] for case, result in cases.items()},
        "entry_ceiling_usd_per_share": entry,
        "bear_downside": downside,
        "nvda_loss_budget": loss_budget,
        "nvda_concentration_cap": NVDA_CAP,
        "nvda_stress_weight_ceiling": risk_cap,
        "nvda_admissible_ceiling": max_nvda,
        "valuation_gate_pass": value_pass,
        "evidence_accepted": evidence_accepted,
        "candidate": candidate,
        "equal_weight_reference": benchmark,
        "paper_action": action,
        "system_ask": "Revise before approval for committee decision use",
    }


if __name__ == "__main__":
    print(json.dumps(evaluate(), indent=2, allow_nan=False))
