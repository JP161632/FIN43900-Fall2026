"""Streamlit entry point for the integrated NVDA paper-allocation review."""
import hashlib
import json

import pandas as pd
import streamlit as st

from analysis import ROOT, evaluate, load_data
from evidence_review import build_prompt, review_filing, validate_review
from joint_stress import joint_stress

st.set_page_config(page_title="NVDA Committee Review", layout="wide")
st.title("NVDA Committee Review")

if "filing_record" not in st.session_state:
    st.session_state.filing_record = None

with st.sidebar:
    st.header("Filing evidence")
    route = st.radio("Review route", ["Manual response", "Purdue GenAI Studio"])
    if route == "Purdue GenAI Studio":
        if st.button("Run filing review", width="stretch"):
            st.session_state.filing_record = None
            try:
                with st.spinner("Reviewing filing evidence…"):
                    st.session_state.filing_record = review_filing()
            except ValueError as error:
                st.error(str(error))
    else:
        if st.button("Load recorded manual review", width="stretch"):
            saved = json.loads((ROOT / "outputs" / "manual-ai-record.json").read_text(encoding="utf-8"))
            st.session_state.filing_record = saved
        with st.expander("Paste a new response"):
            st.code(build_prompt(), language=None)
            response = st.text_area("Paste model response as JSON", height=160)
            if st.button("Validate pasted response", width="stretch"):
                st.session_state.filing_record = {"route": "Manual response", "raw": response}

    record = st.session_state.filing_record
    accepted = False
    if record:
        try:
            review = validate_review(record["raw"])
        except (ValueError, TypeError) as error:
            st.error(f"Evidence rejected. {error}")
        else:
            source = load_data("filing-excerpts.json")[review["source_id"]]
            st.markdown(f"[{source['source']}]({source['url']})")
            st.caption(f"Filed {source['filed']} · {record['route']}")
            st.text(review["quote"])
            st.text(f"Driver: {review['driver']}")
            st.text(review["reasoning"])
            st.text(review["analyst_check"])
            accepted = st.checkbox(
                "I checked the inference and accept it for paper review",
                key="accept_" + hashlib.sha256(record["raw"].encode()).hexdigest(),
            )
        with st.expander("Review record"):
            st.json(record)

with st.sidebar:
    st.header("NVDA stress budget")
    loss_budget = st.radio(
        "Maximum NVDA-only portfolio loss",
        (0.05, 0.10),
        format_func=lambda budget: f"{budget:.0%}",
        horizontal=True,
    )

try:
    result = evaluate(loss_budget=loss_budget, evidence_accepted=accepted)
except (OSError, KeyError, TypeError, ValueError) as error:
    st.error(f"Decision unavailable. {error}")
    st.stop()

st.caption(
    f"Historical snapshot · {result['as_of']} close · Portfolio estimates through "
    f"{result['portfolio_observations'][1]} · 12–24 month review horizon"
)
st.subheader(result["paper_action"])
st.write(result["system_ask"] + ".")
with st.container(horizontal=True, gap="medium"):
    st.metric("Reference price", f"${result['price_usd_per_share']:,.2f}", width=165)
    st.metric("Base entry ceiling", f"${result['entry_ceiling_usd_per_share']:,.2f}", width=165)
    st.metric("Bear-case downside", f"{result['bear_downside']:.1%}", width=165)
    st.metric("Admissible NVDA weight", f"{result['nvda_admissible_ceiling']:.1%}", width=165)

st.subheader("Valuation and stress")
cases = result["valuation_usd_per_share"]
st.markdown(
    f"**DCF low / base / high**  \\${cases['low']:.2f} / \\${cases['base']:.2f} / \\${cases['high']:.2f} per share"
)
st.write(
    f"The {result['nvda_loss_budget']:.0%} loss budget permits a "
    f"{result['nvda_stress_weight_ceiling']:.2%} NVDA weight before the valuation and evidence gates. "
    "The stress holds the other stocks flat."
)
if result["candidate"] is None:
    st.warning("No candidate met the constraints.")
else:
    candidate = result["candidate"]
    reference = result["equal_weight_reference"]
    st.subheader("Paper candidate and equal-weight reference")
    weights = pd.DataFrame({"Paper candidate": candidate["weights"], "Equal weight": reference["weights"]})
    st.dataframe(weights.style.format("{:.0%}"), width="stretch")
    st.write(
        f"Annualized sample volatility **{candidate['annualized_volatility']:.2%}** vs "
        f"**{reference['annualized_volatility']:.2%}**. NVDA-only stress loss "
        f"**{candidate['nvda_stress_loss']:.2%}** vs **{reference['nvda_stress_loss']:.2%}** of portfolio value."
    )
    st.subheader("Illustrative joint stress")
    joint = joint_stress(result)
    shock_summary = " · ".join(f"{ticker} {shock:.1%}" for ticker, shock in joint["shocks"].items())
    st.caption(f"Simultaneous shocks: {shock_summary}. Only the NVDA shock comes from the DCF.")
    st.dataframe(
        pd.DataFrame({
            label: {
                "Joint stress loss": joint[key]["portfolio_loss"],
                "Largest position": joint[key]["largest_weight"],
            }
            for label, key in (
                ("Paper candidate", "paper_candidate"),
                ("Equal weight", "equal_weight"),
                ("Illustrative 40% cap", "illustrative_40pct_cap"),
            )
        }).T.style.format("{:.2%}"),
        width="stretch",
    )
    st.caption("The 40%-cap allocation is a fixed illustration. The 5% NVDA-only budget is separate.")
st.caption("Education only. Historical estimates, no orders or capital deployment.")
st.download_button("Download decision JSON", json.dumps(result, indent=2), "decision.json", "application/json")
