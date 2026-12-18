"""Backtest accounting only. No CHOSEN rule, no broker order, no invented pass numbers."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

NOT_VALIDATED = "NOT VALIDATED"
INSUFFICIENT = "INSUFFICIENT"
PASSED = "PASSED"
FAILED = "FAILED"
DATA_UNAVAILABLE = "DATA UNAVAILABLE"
RESULT_LABELS = (PASSED, FAILED, INSUFFICIENT)
SPLIT = (Decimal("0.6"), Decimal("0.2"), Decimal("0.2"))
MIN_VALIDATE_TRADES = 100


@dataclass(frozen=True)
class BacktestTrade:
    opened_at: datetime
    known_at: datetime
    pnl_r: Decimal
    source: str


@dataclass(frozen=True)
class CostSet:
    spread: Decimal | None
    slippage: Decimal | None
    commission: Decimal | None


@dataclass(frozen=True)
class BacktestResult:
    label: str
    historical_win_probability: str
    split: tuple[Decimal, Decimal, Decimal]
    n_build: int
    n_validate: int
    n_holdout: int
    mean_r_validate: Decimal
    holdout_untouched: bool


def run_backtest(
    trades: Sequence[BacktestTrade],
    costs: CostSet,
    *,
    pass_thresholds: object | None = None,
    walk_forward: bool = True,
    windows: int = 2,
) -> BacktestResult:
    for trade in trades:
        if trade.source == "news_model":
            raise ValueError("news-model output is not backtested")
        _require_utc(trade.opened_at, "opened_at")
        _require_utc(trade.known_at, "known_at")
        if trade.known_at >= trade.opened_at:
            raise ValueError("look-ahead: known_at must be earlier than opened_at")

    empty = BacktestResult(
        label=DATA_UNAVAILABLE,
        historical_win_probability=NOT_VALIDATED,
        split=SPLIT,
        n_build=0,
        n_validate=0,
        n_holdout=0,
        mean_r_validate=Decimal("0"),
        holdout_untouched=True,
    )
    if costs.spread is None or costs.slippage is None or costs.commission is None:
        return empty

    ordered = tuple(sorted(trades, key=lambda row: row.opened_at))
    n = len(ordered)
    n_build = int(n * SPLIT[0])
    n_validate = int(n * SPLIT[1])
    n_holdout = n - n_build - n_validate
    validate = ordered[n_build : n_build + n_validate]
    cost_r = costs.spread + costs.slippage + costs.commission
    nets = tuple(row.pnl_r - cost_r for row in validate)
    mean_r = (sum(nets, Decimal("0")) / Decimal(len(nets))) if nets else Decimal("0")

    if n_validate < MIN_VALIDATE_TRADES:
        label = INSUFFICIENT
    elif walk_forward and windows < 2:
        label = FAILED
    elif pass_thresholds is None:
        label = FAILED
    else:
        label = FAILED

    return BacktestResult(
        label=label,
        historical_win_probability=NOT_VALIDATED,
        split=SPLIT,
        n_build=n_build,
        n_validate=n_validate,
        n_holdout=n_holdout,
        mean_r_validate=mean_r,
        holdout_untouched=True,
    )


def _require_utc(value: datetime, name: str) -> None:
    if value.tzinfo is None:
        raise ValueError(f"{name} must be UTC")
