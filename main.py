"""Meridian Santa Drift Equities - sandbox entrypoint (offline, deterministic).

Copies PREDICTED.json to the output directory and prints the strategy card.
Live trading runs outside the sandbox via live.py against predicted.gg.

Strategy (regime-fit, chosen 2026-12-22 after market analysis, see README):
US equities in a four-session rally into Christmas week (S&P 500 ~7,349,
VIX falling, Santa-rally window ahead), thin holiday liquidity, and the
big PCE/GDP print lands 2026-12-23 13:30 UTC, after this race's deadline.
Scoring is MPPM(gamma=10), which heavily penalises variance, so the bot
keeps total exposure under ~6% of the $100k paper equity, buys small
tranches of SPY/QQQ/MSFT/AAPL only on intraday dips below the session EMA,
takes profit at +0.6%, stops at -0.8%, and flattens before the close.
"""
from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

STRATEGY_CARD = {
    "name": "Meridian Santa Drift Equities",
    "venue": "predicted.gg paper trading",
    "assets": ["SPY", "QQQ", "MSFT", "AAPL"],
    "max_total_exposure_usd": 6000,
    "tranche_usd": 1000,
    "entry": "intraday dip below session EMA20(5m), uptrend day filter",
    "take_profit_pct": 0.6,
    "stop_loss_pct": -0.8,
    "flatten_before_close_min": 20,
    "objective": "MPPM(gamma=10): steady small gains, minimal variance",
}


def main() -> int:
    bot_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", Path(__file__).resolve().parent))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    src = bot_dir / "PREDICTED.json"
    dst = output_dir / "PREDICTED.json"
    try:
        shutil.copyfile(src, dst)
    except OSError as exc:
        print(f"PREDICTED.json could not be copied from {bot_dir}: {exc}", file=sys.stderr)
        return 1
    for key in sorted(STRATEGY_CARD):
        print(f"{key}: {STRATEGY_CARD[key]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
