# NVDA Committee Review

**AI use.** ChatGPT assisted with planning, code, documentation, and the manual filing-evidence run. The application also supports Purdue GenAI Studio for filing review.

**Ownership.** I reviewed the evidence and own the analysis and decision. Education only. This project does not provide investment advice.

## Run from a fresh checkout

Use Python 3.13. From the repository root, enter `projects/capstone` and run:

~~~text
python -m venv .venv
~~~

Activate it with `.\.venv\Scripts\Activate.ps1` on Windows PowerShell or `source .venv/bin/activate` on macOS/Linux, then run:

~~~text
python -m pip install -r requirements-lock.txt
python -m streamlit run app.py
~~~

Open the local URL printed by Streamlit. You should see the paper-admission decision, the per-share DCF range, the two independent gates, and portfolio weights. [Visible baseline](outputs/visible-output.json) records the result without startup. From the capstone directory, `python analysis.py` reproduces its JSON and `python test_capstone.py` verifies the baseline and app entry point.

## Filing evidence

For the live route, set the server's `GENAI_API_KEY` and `GENAI_MODEL` environment variables using the names in `.env.example`. The app reads environment variables at runtime. Use a model ID available to your Purdue account. Start Streamlit in that environment, then click **Run filing review**. [Purdue API setup](https://docs.rcac.purdue.edu/services/genai/api/)

For a cold run without an account, select **Manual response** and click **Load recorded manual review**, or open **Paste a new response** for the exact prompt and a place to paste a model's unedited JSON reply. The recorded response is in [the manual evidence record](outputs/manual-ai-record.json). The app checks exact quotation, filing ID, and response fields. Read the filing and check the stated inference before accepting it. Evidence approval is session-local. Both a qualifying price and accepted evidence are required for a positive allocation.

The sidebar's **NVDA stress budget** starts at 5%. Switch to 10% to replay the published changed-input sensitivity on screen, then switch back to 5% for the historical baseline.

## How the pieces connect

The app also shows a separate joint stress that applies the same shocks to the paper candidate, equal-weight reference, and a fixed 40%-cap illustration. From the capstone directory, run `python joint_stress.py` to reproduce the [saved sensitivity](outputs/joint-stress.json).

The Project 1 DCF produces a low, base, and high equity value in USD per share. The low case divided by the reference price gives the NVDA-only stress shock. The optimizer uses the smaller of the 25% position cap and 5% loss budget divided by that shock, then adds the valuation and evidence gates. Project 2's full-investment grid compares the minimum estimated volatility candidate with equal weighting under the historical 10% annualized sample-mean screen. The full equal-weight vector is a benchmark and may violate the proposed stress mandate.

See the [decision memo](docs/decision-memo.md), [validation and AI-use record](docs/validation-and-ai-use.md), and [source map](docs/valuation-source-map.md). The capstone's Project 2 inputs are derived estimates. The underlying vendor price histories stay with the source project. `python rebuild_portfolio_inputs.py` regenerates the snapshot when the sibling Project 2 checkout and its original data are available.

For optional hosting, point a Streamlit-compatible service to this app and install the package versions in this directory's requirements file. Configure the Purdue credentials in the service environment only if the service supports restricted access. The documented manual route remains usable without a hosted credential.
