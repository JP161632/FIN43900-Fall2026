"""Regenerate the publishable aggregate from a local Project 2 checkout."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "project-2"))
from analysis import audit_sources, estimates, sha

prices, sources = audit_sources()
prices = prices.loc[:"2026-09-10"].tail(37)
returns = prices.pct_change(fill_method=None).dropna()
sleeves, correlation = estimates(returns)
snapshot = {
    "first_price_date": prices.index[0].date().isoformat(),
    "last_price_date": prices.index[-1].date().isoformat(),
    "months": len(returns),
    "sleeves": sleeves,
    "correlation": correlation,
    "original_csv_sha256": sha(ROOT.parent / "project-2/data/prices.csv"),
    "sources": [{key: source[key] for key in
                 ("ticker", "download_url", "retrieved_at_utc", "raw_sha256")} for source in sources],
}
(ROOT / "data/portfolio-estimates.json").write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
