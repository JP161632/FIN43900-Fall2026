"""Run baseline, integration, output guard and Streamlit checks without an AI key."""
from copy import deepcopy
import json
import math
import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

from analysis import ROOT, downside_cap, evaluate, load_data
from evidence_review import validate_review
from joint_stress import joint_stress
from vendor.valuation import dcf_cashflows


class CapstoneChecks(unittest.TestCase):
    def test_known_answers(self):
        self.assertAlmostEqual(dcf_cashflows([100], .10, 0, terminal_cf=10)["enterprise_value"], (100 + 10 / .10) / 1.10)
        downside, cap = downside_cap(100, 50, .05)
        self.assertAlmostEqual(downside, .50)
        self.assertAlmostEqual(cap, .10)
        self.assertAlmostEqual(cap * downside, .05)

    def test_baseline_and_benchmark(self):
        baseline = evaluate()
        self.assertAlmostEqual(baseline["valuation_usd_per_share"]["base"], 118.58486735166377)
        self.assertFalse(baseline["valuation_gate_pass"])
        self.assertEqual(baseline["candidate"]["weights"]["NVDA"], 0)
        self.assertGreater(baseline["equal_weight_reference"]["nvda_stress_loss"], .05)
        self.assertTrue(math.isclose(sum(baseline["candidate"]["weights"].values()), 1))

    def test_shared_input_failure(self):
        with self.assertRaisesRegex(ValueError, "positive prices"):
            evaluate(price=0)
        snapshot = deepcopy(load_data("portfolio-estimates.json"))
        snapshot["last_price_date"] = "2026-09-30"
        with patch("analysis.load_data", side_effect=[load_data("valuation-inputs.json"), snapshot]):
            with self.assertRaisesRegex(ValueError, "beyond the valuation date"):
                evaluate()

    def test_synthetic_valuation_risk_and_evidence_disagree(self):
        inputs = {
            "identity": {"valuation_date": "2020-01-02"},
            "market": {"price": 100.0},
        }
        snapshot = {
            "first_price_date": "2017-01-01",
            "last_price_date": "2020-01-01",
            "months": 36,
            "sleeves": {
                ticker: {"return": .12, "volatility": vol, "reserve_eligible": False}
                for ticker, vol in (("NVDA", .05), ("MSFT", .30), ("TSM", .30), ("QCOM", .30))
            },
            "correlation": [[int(i == j) for j in range(4)] for i in range(4)],
        }
        valuations = [{"per_share": 50.0}, {"per_share": 140.0, "entry_ceiling": 112.0}, {"per_share": 175.0}]
        for approved in (False, True):
            with patch("analysis.load_data", side_effect=[inputs, snapshot]), patch(
                "analysis.valuation.valuation", side_effect=valuations
            ):
                result = evaluate(evidence_accepted=approved)
            self.assertTrue(result["valuation_gate_pass"])
            self.assertEqual(result["system_ask"], "Revise before approval for committee decision use")
            self.assertEqual(result["candidate"]["weights"]["NVDA"], .10 if approved else 0)
            self.assertAlmostEqual(result["candidate"]["nvda_stress_loss"], .05 if approved else 0)
            self.assertGreater(result["equal_weight_reference"]["nvda_stress_loss"], .05)

    def test_quote_guard(self):
        excerpt = load_data("filing-excerpts.json")["FY26-K-export"]["excerpt"]
        fixture = {"source_id": "FY26-K-export", "quote": excerpt, "driver": "gross margin",
                   "reasoning": "Fixture.", "analyst_check": "Fixture."}
        self.assertEqual(validate_review(json.dumps(fixture)), fixture)
        with self.assertRaisesRegex(ValueError, "did not match"):
            validate_review(json.dumps({**fixture, "quote": excerpt + " Quantified impact: 20%."}))

    def test_cold_entrypoint(self):
        app = AppTest.from_file(str(ROOT / "app.py")).run(timeout=20)
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.subheader[0].value, "Defer NVDA paper admission")
        self.assertEqual(app.metric[0].value, "$218.36")
        self.assertEqual(app.metric[3].value, "0.0%")
        self.assertEqual(app.subheader[-1].value, "Illustrative joint stress")

    def test_joint_stress_and_concentration_tradeoff(self):
        stress = joint_stress(evaluate())
        self.assertAlmostEqual(stress["paper_candidate"]["portfolio_loss"], .55 * .20 + .45 * .30)
        self.assertAlmostEqual(stress["equal_weight"]["portfolio_loss"], (.7438618502510539 + .20 + .30 + .25) / 4)
        capped = stress["illustrative_40pct_cap"]
        self.assertAlmostEqual(capped["portfolio_loss"], .40 * .20 + .40 * .30 + .20 * .25)
        self.assertLess(capped["largest_weight"], stress["paper_candidate"]["largest_weight"])
        self.assertGreater(capped["portfolio_loss"], stress["paper_candidate"]["portfolio_loss"])
        with self.assertRaisesRegex(ValueError, "between 0% and 100%"):
            joint_stress({**evaluate(), "bear_downside": 1.01})

    def test_recorded_manual_review_through_app(self):
        record_path = ROOT / "outputs" / "manual-ai-record.json"
        record = json.loads(record_path.read_text(encoding="utf-8"))
        app = AppTest.from_file(str(ROOT / "app.py")).run(timeout=20)
        app.radio[0].set_value("Manual response").run()
        app.text_area[0].set_value(record["raw"])
        next(button for button in app.button if button.label == "Validate pasted response").click().run()
        self.assertEqual(len(app.error), 0)
        app.checkbox[0].check().run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.subheader[0].value, "Defer NVDA paper admission")

        quote = validate_review(record["raw"])["quote"]
        tampered = json.loads(record["raw"])
        tampered["quote"] = quote + " This unsupported sentence was added."
        app.text_area[0].set_value(json.dumps(tampered))
        next(button for button in app.button if button.label == "Validate pasted response").click().run()
        self.assertEqual(len(app.exception), 0)
        self.assertIn("Evidence rejected", app.error[0].value)
        self.assertEqual(len(app.checkbox), 0)

    def test_reviewer_can_replay_locked_change_and_load_review(self):
        app = AppTest.from_file(str(ROOT / "app.py")).run(timeout=20)
        self.assertEqual(app.radio[0].value, "Manual response")
        next(button for button in app.button if button.label == "Load recorded manual review").click().run()
        self.assertEqual(len(app.error), 0)
        self.assertEqual(len(app.checkbox), 1)
        app.radio[1].set_value(.10).run()
        self.assertEqual(len(app.exception), 0)
        self.assertTrue(any("13.44%" in item.value for item in app.markdown))
        self.assertEqual(app.metric[3].value, "0.0%")
        self.assertEqual(app.subheader[0].value, "Defer NVDA paper admission")


if __name__ == "__main__":
    unittest.main(verbosity=2)
