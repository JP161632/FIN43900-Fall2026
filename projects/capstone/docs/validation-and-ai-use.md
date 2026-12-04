# Validation and AI use

## Decision and data boundary

The baseline is a September 10, 2026 historical committee evaluation, with July 26 financial statements and the September 10 unadjusted USD close. See the [Project 1 input lineage](valuation-source-map.md), including filing dates, calculation definitions, assumptions and valuation conventions. The valuation code and input file are copied from Project 1. The risk engine is copied from Project 2. The optimizer retains Project 2's 5-percentage-point grid and historical 10% arithmetic return hurdle, and adds a DCF-linked NVDA cap and gates. The 5% loss budget, 25% single-name NVDA cap and zero opening weight are capstone policy assumptions. The position cap applies to NVDA alone.

The [portfolio snapshot](../data/portfolio-estimates.json) uses 36 monthly adjusted-close returns from prices dated August 31, 2023 to August 31, 2026. The September 30 observation is excluded. Each monthly observation is the last trading-day adjusted close. Monthly simple returns are annualized as mean times 12 and sample standard deviation times square root of 12. The stored snapshot records the original CSV hash, provider URLs, retrieval times and raw hashes. The rebuild script uses the prior project's audit to reconstruct monthly observations from the raw sources, then truncates and estimates. The later October retrieval may include vendor revisions, so this is retrospective. The release contains derived estimates and excludes vendor price histories pending redistribution rights. No prices are imputed.

## Independent tests and decision consequences

The December 4 pre-recording audit rechecked all four source archives against their hashes and reconstructed 61 monthly prices per ticker in the original Project 2 snapshot. The capstone takes 37 monthly prices through August 2026 and computes 36 returns. All published return, volatility and correlation entries matched the independently rebuilt snapshot exactly. Reproducing this source-level check requires the original Project 2 files.

| Check | Expected | Baseline result |
| --- | --- | --- |
| Hand DCF | $100 year-one FCFF and $10 terminal cash flow at 10% WACC, zero growth produce $181.8182 PV | Pass |
| Hand stress | $100 reference, $50 bear value, 5% budget imply a 10% cap with 5% portfolio loss | Pass |
| Prior model regression | Base DCF $118.5849/share and entry screen fails at $218.36 | Pass |
| Cross-component failure | An invalid shared reference price withholds the combined decision | Pass |
| Timing failure | September 30 portfolio observations fail at the September 10 boundary | Pass |
| Benchmark | 25% times 74.39% equals 18.60% NVDA-only portfolio loss, exceeding 5% | Pass |
| Synthetic cross-component disagreement | A price below the entry ceiling still admits 0% with evidence pending; after acceptance, the synthetic risk budget limits NVDA to 10%, while equal weight breaches the budget | Pass |
| AI guard failure | A valid filing ID paired with a manipulated quote is rejected | Pass |
| Manual AI workflow | Recorded response loads and can be accepted in the app. A modified quote is rejected with no approval control. | Pass |
| Reviewer controls | The recorded manual review loads without credentials. Replaying 10% in the live app shows a 13.44% stress ceiling, a 0% admissible weight and the same defer decision. | Pass |
| Streamlit entry point | Baseline app renders $218.36 and 0.0% admissible NVDA weight | Pass |

A fresh CPython 3.13 Windows virtual environment was provisioned on December 4, 2026. The first sandboxed package install could not reach the package index. With approved network access, the install succeeded and `pip check` reported no broken requirements. Streamlit started over loopback and both its health endpoint and root returned HTTP 200. The app tests passed and fresh analysis JSON matched the frozen output exactly. Reproduce the automated checks with `python test_capstone.py`. The recorded test fixture for the bad quote is synthetic. The arithmetic stress is conditional and excludes other asset moves, liquidity and execution costs. The training sample is familiar and narrow. A prospective period and a multi-name stress are needed before using the app for actual allocation. No untouched holdout is claimed.

## Locked Changed-Input Record

The student's original prediction was preserved verbatim in a [GitHub commit](https://github.com/JP161632/FIN43900-Fall2026/blob/22bee2900531c1d0384e208f155d73e4bf176646/projects/capstone/docs/locked-prediction.md) and verified on GitHub before execution. GitHub reports the commit at 16:29:40 UTC on December 4, 2026. The [paired result](../outputs/locked-scenario.json) was recorded at 16:30:06 UTC.

| Item | Baseline | Locked change |
| --- | ---: | ---: |
| NVDA-only stress loss limit (% of whole portfolio value) | 5.00% | 10.00% |
| NVDA bear downside (% of share price) | 74.39% | 74.39% |
| NVDA stress-only weight ceiling (% of portfolio value) | 6.72% | 13.44% |
| NVDA admissible weight after all gates (% of portfolio value) | 0.00% | 0.00% |
| Paper admission decision | Defer | Defer |
| System decision | Revise before approval | Revise before approval |

The student predicted the stress-only ceiling would rise and that paper admission would remain deferred. Both matched the result. The 25% NVDA concentration cap did not bind. The price remained above the entry ceiling at $218.36 versus $94.87, and the filing review remained unaccepted in both runs. The price gate alone sufficed to block admission. The equal-weight benchmark still exceeded the doubled loss budget at an 18.60% shock loss. Reproduce with `python run_locked_scenario.py` from the capstone directory.

## Joint stress sensitivity

Run `python joint_stress.py` to reproduce the [saved output](../outputs/joint-stress.json). At fixed opening weights, each name's loss contribution is its weight times the absolute shock. All four shocks occur together, with no rebalancing during the scenario. The NVDA shock comes from the DCF bear case. The other shocks are analyst-selected illustrations, with no implied probabilities or estimated co-movement.

| Shock vector | NVDA | MSFT | TSM | QCOM |
| --- | ---: | ---: | ---: | ---: |
| Simultaneous price changes | −74.39% | −20.00% | −30.00% | −25.00% |

| Allocation | Largest name | Joint loss |
| --- | ---: | ---: |
| Paper candidate (0/55/45/0) | 55% | 24.50% |
| Equal weight (25/25/25/25) | 25% | 37.35% |
| Fixed 40%-cap illustration (0/40/40/20) | 40% | 25.00% |

The candidate check is 0.55 × 20% + 0.45 × 30% = 24.50%. The fixed 40%-cap illustration reduces concentration while lifting loss by 0.50 percentage points in this stress. The app displays the common shock and the three results. The automated suite checks all three loss values and rejects a shock outside the supported loss range. This sensitivity leaves the original NVDA-only budget, locked exercise and committee votes intact. Approval still calls for an agreed concentration policy, broader stresses and prospective testing.

## AI review

The app's API call is `evidence_review.py::review_filing`. The filing question asks a model to connect an issuer disclosure to a DCF driver and propose a human check. The software verifies provenance by matching an exact quote and source identifier. The human approval step checks whether the inference is warranted, and whether the analyst check is meaningful. Missing or invalid evidence blocks positive admission. The API key and model ID are set outside the repo. The response, precise prompt and model/date details are retained for the manual route.

The [manual run](../outputs/manual-ai-record.json) used ChatGPT Codex as a fallback because the Purdue environment was unavailable. The model proposed gross margin as the relevant driver. The review challenged it on accounting classification and recurrence. The filing excerpt supports a risk of charges without establishing which line item would absorb them or how often they recur. The Q2 10-Q confirms that a historical H20 charge affected gross margin. That supports the mechanism without establishing a future recurring amount. The student accepted it as a risk flag for paper review and kept forecast margins as modeled. The bear case already has lower gross margins and a separate one-time $10 billion year-one operating charge below gross profit. Applying another margin haircut for the same charge would double count the modeled effect. See the [student's original disposition](student-ai-disposition.md). [Q2 10-Q, Gross Profit and Gross Margin](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm) The automated guard accepted the faithful quote and rejected an altered quote. A separate Streamlit interaction check loaded the recorded manual reply, accepted its inference for the test session, confirmed the baseline decision, and rejected a tampered reply.

ChatGPT also assisted with planning, code, and writing during this December 2026 working session. Model build details were unavailable. Verify the finance and final recommendation before attesting to ownership.
