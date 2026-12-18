"""Seven-day forward run. Label is SMOKE TEST. It never replaces 12-week paper."""

from __future__ import annotations

from dataclasses import dataclass

NOT_VALIDATED = "NOT VALIDATED"
SMOKE_TEST = "SMOKE TEST"
PAPER = "paper"
SMOKE_DAYS = 7


@dataclass(frozen=True)
class SmokeRun:
    label: str
    historical_win_probability: str
    days: int
    buy_sell_recorded: bool
    counts_as_paper: bool


def start_smoke(*, days: int = SMOKE_DAYS) -> SmokeRun:
    """Stage 1 analysis only. No BUY/SELL. Not paper. Not a win probability."""
    if days != SMOKE_DAYS:
        raise ValueError("smoke test is 7 days")
    return SmokeRun(
        label=SMOKE_TEST,
        historical_win_probability=NOT_VALIDATED,
        days=SMOKE_DAYS,
        buy_sell_recorded=False,
        counts_as_paper=False,
    )
