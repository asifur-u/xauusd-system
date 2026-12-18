"""Closed-trade stats in R. Under 100 samples is INSUFFICIENT. Not a win probability."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from decimal import Decimal

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
INSUFFICIENT = "INSUFFICIENT"
NOT_VALIDATED = "NOT VALIDATED"
_MIN = 100
_SIDES = frozenset({"BUY", "SELL"})


@dataclass(frozen=True, slots=True)
class ClosedR:
    side: str
    result_r: Decimal


@dataclass(frozen=True, slots=True)
class Performance:
    status: str
    sample_size: int
    win_rate: Decimal | str
    profit_factor: Decimal | str
    expectancy_r: Decimal | str
    max_drawdown_r: Decimal | str
    historical_win_probability: str


def performance(rows: Sequence[ClosedR] | None) -> Performance:
    """No number until 100 closed R results. Win probability stays NOT VALIDATED."""
    if rows is None or any(item.side not in _SIDES for item in rows):
        return _blank(0, DATA_UNAVAILABLE)
    size = len(rows)
    if size < _MIN:
        return _blank(size, INSUFFICIENT)
    results = [item.result_r for item in rows]
    wins = [item for item in results if item > 0]
    losses = [item for item in results if item < 0]
    gross_loss = sum((-item for item in losses), Decimal(0))
    factor: Decimal | str = (
        DATA_UNAVAILABLE if gross_loss == 0 else sum(wins, Decimal(0)) / gross_loss
    )
    return Performance(
        status="OK",
        sample_size=size,
        win_rate=Decimal(len(wins)) / Decimal(size),
        profit_factor=factor,
        expectancy_r=sum(results, Decimal(0)) / Decimal(size),
        max_drawdown_r=_drawdown(results),
        historical_win_probability=NOT_VALIDATED,
    )


def _drawdown(results: list[Decimal]) -> Decimal:
    running = Decimal(0)
    peak = Decimal(0)
    worst = Decimal(0)
    for item in results:
        running += item
        if running > peak:
            peak = running
        drop = peak - running
        if drop > worst:
            worst = drop
    return worst


def _blank(size: int, status: str) -> Performance:
    return Performance(
        status,
        size,
        DATA_UNAVAILABLE,
        DATA_UNAVAILABLE,
        DATA_UNAVAILABLE,
        DATA_UNAVAILABLE,
        NOT_VALIDATED,
    )
