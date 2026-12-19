"""Backtest accounting only. No CHOSEN rule, no broker order, no invented pass numbers."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta
from decimal import Decimal

NOT_VALIDATED = "NOT VALIDATED"
INSUFFICIENT = "INSUFFICIENT"
PASSED = "PASSED"
FAILED = "FAILED"
DATA_UNAVAILABLE = "DATA UNAVAILABLE"
RESULT_LABELS = (PASSED, FAILED, INSUFFICIENT)
SPLIT = (Decimal("0.6"), Decimal("0.2"), Decimal("0.2"))
MIN_VALIDATE_TRADES = 100
MIN_SPAN_DAYS = 3 * 365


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
class PassThresholds:
    """Frozen strategy-v1 section 5 numbers. Do not invent replacements."""

    min_mean_r: Decimal = Decimal("0.15")
    max_drawdown_r: Decimal = Decimal("10")
    min_profit_factor: Decimal = Decimal("1.3")
    max_month_share: Decimal = Decimal("0.3")
    min_positive_window_share: Decimal = Decimal("0.6")
    min_years: int = 3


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
    billed = (costs.spread, costs.slippage, costs.commission)
    if any(not value.is_finite() or value < 0 for value in billed):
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
    elif not isinstance(pass_thresholds, PassThresholds):
        label = FAILED
    elif not _passes(ordered, validate, nets, mean_r, pass_thresholds, windows, walk_forward):
        label = FAILED
    else:
        label = PASSED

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


def _passes(
    ordered: tuple[BacktestTrade, ...],
    validate: tuple[BacktestTrade, ...],
    nets: tuple[Decimal, ...],
    mean_r: Decimal,
    gates: PassThresholds,
    windows: int,
    walk_forward: bool,
) -> bool:
    span = ordered[-1].opened_at - ordered[0].opened_at
    if span < timedelta(days=MIN_SPAN_DAYS) or span < timedelta(days=gates.min_years * 365):
        return False
    if mean_r <= gates.min_mean_r:
        return False
    if _drawdown(nets) >= gates.max_drawdown_r:
        return False
    factor = _profit_factor(nets)
    if factor is None or factor <= gates.min_profit_factor:
        return False
    if _month_share(validate, nets) > gates.max_month_share:
        return False
    if walk_forward:
        means = _window_means(nets, windows)
        if len(means) < 2:
            return False
        positive = sum(1 for item in means if item > 0)
        if Decimal(positive) / Decimal(len(means)) < gates.min_positive_window_share:
            return False
    return True


def _drawdown(nets: tuple[Decimal, ...]) -> Decimal:
    peak = running = Decimal(0)
    worst = Decimal(0)
    for net in nets:
        running += net
        if running > peak:
            peak = running
        drop = peak - running
        if drop > worst:
            worst = drop
    return worst


def _profit_factor(nets: tuple[Decimal, ...]) -> Decimal | None:
    wins = sum((item for item in nets if item > 0), Decimal(0))
    losses = sum((item for item in nets if item < 0), Decimal(0))
    if losses == 0:
        return None if wins <= 0 else wins
    return wins / abs(losses)


def _month_share(validate: tuple[BacktestTrade, ...], nets: tuple[Decimal, ...]) -> Decimal:
    buckets: dict[tuple[int, int], Decimal] = {}
    for trade, net in zip(validate, nets, strict=True):
        key = (trade.opened_at.year, trade.opened_at.month)
        buckets[key] = buckets.get(key, Decimal(0)) + net
    total = sum(buckets.values(), Decimal(0))
    if total <= 0 or not buckets:
        return Decimal("1")
    return max(buckets.values()) / total


def _window_means(nets: tuple[Decimal, ...], windows: int) -> tuple[Decimal, ...]:
    if windows < 2 or len(nets) < windows:
        return ()
    size = len(nets) // windows
    if size < 1:
        return ()
    rows: list[Decimal] = []
    for index in range(windows):
        stop = (index + 1) * size if index < windows - 1 else len(nets)
        chunk = nets[index * size : stop]
        if not chunk:
            return ()
        rows.append(sum(chunk, Decimal(0)) / Decimal(len(chunk)))
    return tuple(rows)


def _require_utc(value: datetime, name: str) -> None:
    if value.tzinfo is None or value.utcoffset() != timedelta(0):
        raise ValueError(f"{name} must be UTC")
