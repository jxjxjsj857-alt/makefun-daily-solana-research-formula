"""make.fun entry — The Daily Solana Research Formula.

Writes one practical AI workflow formula (1-600 characters, UTF-8) for
automating daily Solana market research and alerting, to /output/entry.txt.

Stdlib only, no network, deterministic. Set the OUTPUT_PATH environment
variable to override the output location (used for local testing).
"""

import os
from pathlib import Path

FORMULA = (
    "Daily Solana Research Formula \u2014 06:00 UTC: 1) INGEST Birdeye + "
    "Jupiter price/volume, Helius webhooks (whale wallets, new mints), "
    "Solscan flows, LunarCrush social. 2) SCORE: 24h price z-score vs 30d; "
    "volume >2x 7d median; whale net inflow >$500k; mentions +150% WoW; "
    "flag if 2+ fire. 3) FILTER: drop <$1M mcap, <$50k daily volume, or <3 "
    "independent signals. 4) ALERT Telegram P1/P2, dedupe token+signal 6h, "
    "quiet 02:00-05:00 UTC except P1. 5) OPS: retry 3x/30s, cache last-good "
    "data, page on missing feed >10 min, $5/day cost cap, log every decision."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate(formula: str) -> None:
    """Gate: 1-600 chars, not only whitespace, exactly one line."""
    assert 1 <= len(formula) <= 600, f"formula is {len(formula)} chars"
    assert formula.strip(), "formula must not be only whitespace"
    assert "\n" not in formula, "formula must be exactly one line"


def main() -> None:
    validate(FORMULA)
    path = Path(OUTPUT_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
