# Validation and AI use

## Decision and data boundary

The baseline is a September 10, 2026 historical committee evaluation, with July 26 financial statements and the September 10 unadjusted USD close. See the [Project 1 input lineage](valuation-source-map.md), including filing dates, calculation definitions, assumptions and valuation conventions. The valuation code and input file are copied from Project 1. The risk engine is copied from Project 2. The optimizer retains Project 2's 5-percentage-point grid and historical 10% arithmetic return hurdle, and adds a DCF-linked NVDA cap and gates. The 5% loss budget, 25% single-name NVDA cap and zero opening weight are capstone policy assumptions. The position cap applies to NVDA alone.

The [portfolio snapshot](../data/portfolio-estimates.json) uses 36 monthly adjusted-close returns from prices dated August 31, 2023 to August 31, 2026. The September 30 observation is excluded. Each monthly observation is the last trading-day adjusted close. Monthly simple returns are annualized as mean times 12 and sample standard deviation times square root of 12. The stored snapshot records the original CSV hash, provider URLs, retrieval times and raw hashes. The rebuild script uses the prior project's audit to reconstruct monthly observations from the raw sources, then truncates and estimates. The later October retrieval may include vendor revisions, so this is retrospective. The release contains derived estimates and excludes vendor price histories pending redistribution rights. No prices are imputed.

## Independent tests and decision consequences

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
| Streamlit entry point | Baseline app renders $218.36 and 0.0% admissible NVDA weight | Pass |

A fresh CPython 3.13 Windows virtual environment was provisioned on December 4, 2026. The first sandboxed package install could not reach the package index. With approved network access, the install succeeded and `pip check` reported no broken requirements. Streamlit started over loopback and both its health endpoint and root returned HTTP 200. The app tests passed and fresh analysis JSON matched the frozen output exactly. Reproduce the automated checks with `python test_capstone.py`. The recorded test fixture for the bad quote is synthetic. The arithmetic stress is conditional and excludes other asset moves, liquidity and execution costs. The training sample is familiar and narrow. A prospective period and a multi-name stress are needed before using the app for actual allocation. No untouched holdout is claimed.

## Locked Changed-Input Record

**Pending the student-authored, AI-off prediction and a GitHub commit containing it.** Keep the original prediction verbatim and record the commit permalink. Record the exact old/new values and units, predicted metric direction and decision, executed values and direction, actual decision effect, and an explanation of any difference. The locked scenario has yet to run.

## AI review

The app's API call is `evidence_review.py::review_filing`. The filing question asks a model to connect an issuer disclosure to a DCF driver and propose a human check. The software verifies provenance by matching an exact quote and source identifier. The human approval step checks whether the inference is warranted, and whether the analyst check is meaningful. Missing or invalid evidence blocks positive admission. The API key and model ID are set outside the repo. The response, precise prompt and model/date details are retained for the manual route.

The [manual run](../outputs/manual-ai-record.json) used ChatGPT Codex as a fallback because the Purdue environment was unavailable. The model proposed gross margin as the relevant driver. The review challenged it on accounting classification and recurrence. The filing excerpt supports a risk of charges without establishing which line item would absorb them or how often they recur. The Q2 10-Q confirms that a historical H20 charge affected gross margin. That supports the mechanism without establishing a future recurring amount. The low case already contains a separate supply-charge assumption, so the review adds no further haircut and awaits the student's decision on acceptance. [Q2 10-Q, Gross Profit and Gross Margin](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm) The automated guard accepted the faithful quote and rejected an altered quote. A separate Streamlit interaction check loaded the recorded manual reply, accepted its inference for the test session, confirmed the baseline decision, and rejected a tampered reply.

ChatGPT also assisted with planning, code, and writing during this December 2026 working session. Model build details were unavailable. Verify the finance and final recommendation before attesting to ownership.
