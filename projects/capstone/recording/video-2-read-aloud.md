# Video 2 · Technical walkthrough

**Target** 6–8 minutes. **Maximum** 10 minutes. Record the desktop and webcam. Open a separate terminal for the live baseline tests.

### 0:00 · Show README.md

[SCREEN: In VS Code, open [README.md](../README.md#run-from-a-fresh-checkout) at **Run from a fresh checkout**. Point to the startup command and the visible baseline link.]

“I used ChatGPT to help write and test the application, document the inputs, and run the recorded manual filing review. For this project, I used the documented manual response. I reviewed and own the analysis and decision. This project is for education and does not provide investment advice.

“The README starts from Python 3.13 and a pinned environment. It points to a visible JSON baseline for a reviewer who wants the result directly. The app computes the same baseline from two data inputs. One is the earlier DCF snapshot with its source map. The other is a set of portfolio estimates rebuilt from the earlier adjusted-price history.”

### 1:00 · Show input files and analysis.py

[SCREEN: Open [valuation inputs](../data/valuation-inputs.json) at the top for the reference price. At “For portfolio risk,” switch to [portfolio estimates](../data/portfolio-estimates.json) and point to the dates and 36 returns. Scroll to its `sources` list when you mention retrieval dates and hashes.]

“The valuation uses the unadjusted September tenth closing price because the DCF is in dollars per share. For portfolio risk, the monthly returns use adjusted closes. I exclude September month-end because it falls after the valuation date. Thirty-six monthly returns through August give the estimated volatility and correlation. The source record gives the original provider, retrieval time and hashes, and flags the retrospective data limitation.”

[SCREEN: Open [analysis.py at downside_cap](../analysis.py#L19). While reading the next paragraph, scroll to [allocations](../analysis.py#L29) at “portfolio enumerator,” then to [evaluate](../analysis.py#L55) at “If the base entry price.” Point to `value_pass` and `max_nvda`.]

“The low DCF case implies a loss of roughly seventy-four point four percent from the reference price. At a five percent portfolio loss budget, the mathematical NVIDIA ceiling is about six point seven percent. The portfolio enumerator uses five-percentage-point weights. It checks the ticker ceiling and historical sample hurdle, then compares volatility among feasible candidates. If the base entry price or the filing evidence fails, the NVIDIA weight limit is zero.”

### 2:45 · Show evidence_review.py

[SCREEN: Open [evidence_review.py at validate_review](../evidence_review.py#L26). Point to the match between `review["quote"]` and the stored excerpt.]

“For the manual run, I used the saved prompt and loaded the recorded reply in the sidebar. The app validates the response before asking for an analyst decision. The code checks the response fields, filing identifier and exact quotation. The analyst checks whether the inference follows from the evidence. A verified quote can still support a weak conclusion, which is why there is a separate acceptance step.”

### 3:40 · Run the checks live

[SCREEN: Switch to the second PowerShell terminal in the capstone folder. Paste the command. Leave the results visible while you read the explanation.]

~~~powershell
& .\.venv\Scripts\python.exe .\test_capstone.py
~~~

“These tests check the hand-calculated discounted cash flow and loss cap. They catch an invalid shared reference price and a portfolio snapshot containing observations beyond the valuation date. They also verify the quote guard and the baseline screen in Streamlit. The clean-environment run reproduced the visible output.”

[SCREEN: Switch from the terminal to the [locked results table](../docs/validation-and-ai-use.md#locked-changed-input-record). Point to the 5% and 10% columns.]

“The prediction was on GitHub before execution. We changed only the NVDA loss budget, from five to ten percent of the portfolio. The stress-only ceiling doubled from six point seven two to thirteen point four four percent. The bear downside, price, and filing status stayed fixed. The admissible weight remained zero, which is what I predicted.”

### 5:20 · Switch to the running app

[SCREEN: Switch to the [live app](http://localhost:8501/). Show **Manual response** and click **Load recorded manual review**. You can replay the saved case by choosing **10%**, pointing to **13.44%** and **0.0%**, then returning to **5%**. Read the next paragraph with the four cards visible.]

“Here is the app at the historical baseline. It shows the price, entry ceiling, bear downside, and admissible weight. The candidate and equal-weight benchmark are visible underneath, and the JSON can be downloaded. The single-name shock holds the other stocks flat. The historical volatility estimates and benchmark explain this example, while the memo states the additional evidence needed for decision use.”

[SCREEN: Scroll down past the candidate weights to **Illustrative joint stress**. Keep all three rows visible for the closing paragraph.]

“The separate joint stress multiplies each opening weight by its assumed loss and adds the four contributions. It shows twenty-four point five percent for the candidate and thirty-seven point three five percent for equal weight. The test suite checks those calculations and the fixed forty percent cap illustration.”
