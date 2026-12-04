"""Illustrative joint stress, separate from the locked input exercise."""
import json
import math

from analysis import TICKERS, evaluate
from vendor.portfolio import validate_weights


def joint_stress(decision):
    """Apply one simultaneous shock vector to fixed opening weights."""
    shocks = {"NVDA": -decision["bear_downside"], "MSFT": -.20, "TSM": -.30, "QCOM": -.25}
    if any(not math.isfinite(shock) or not -1 <= shock <= 0 for shock in shocks.values()):
        raise ValueError("Stress shocks must be finite losses between 0% and 100%.")

    def summarize(weights):
        validate_weights(weights, dict.fromkeys(TICKERS))
        contributions = {ticker: -weights[ticker] * shocks[ticker] for ticker in TICKERS}
        return {
            "weights": weights,
            "loss_contribution": contributions,
            "portfolio_loss": sum(contributions.values()),
            "largest_weight": max(weights.values()),
        }

    candidate = decision["candidate"]
    return {
        "as_of": decision["as_of"],
        "shocks": shocks,
        "paper_candidate": summarize(candidate["weights"]) if candidate else None,
        "equal_weight": summarize(decision["equal_weight_reference"]["weights"]),
        "illustrative_40pct_cap": summarize({"NVDA": 0, "MSFT": .40, "TSM": .40, "QCOM": .20}),
    }


if __name__ == "__main__":
    print(json.dumps(joint_stress(evaluate()), indent=2, allow_nan=False))
