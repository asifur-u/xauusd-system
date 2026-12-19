"""T-063 backtest gate. No engine, no CHOSEN rule, no invented pass numbers."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal
from types import ModuleType
from typing import Any

import pytest

_T0 = datetime(2020, 1, 1, tzinfo=UTC)
NOT_VALIDATED = "NOT VALIDATED"
INSUFFICIENT = "INSUFFICIENT"
PASSED = "PASSED"
FAILED = "FAILED"
DATA_UNAVAILABLE = "DATA UNAVAILABLE"
MIN_VALIDATE = 100


def _bt() -> ModuleType:
    import xauusd.validation.backtest as backtest

    return backtest


def _trade(
    bt: ModuleType,
    *,
    i: int,
    known_lag_s: int = 60,
    pnl_r: str = "1.0",
    source: str = "price",
) -> Any:
    opened = _T0 + timedelta(days=i)
    return bt.BacktestTrade(
        opened_at=opened,
        known_at=opened - timedelta(seconds=known_lag_s),
        pnl_r=Decimal(pnl_r),
        source=source,
    )


def _costs(
    bt: ModuleType, *, spread: str = "0.1", slippage: str = "0.05", commission: str = "0.02"
) -> Any:
    return bt.CostSet(
        spread=Decimal(spread),
        slippage=Decimal(slippage),
        commission=Decimal(commission),
    )


def _run(
    bt: ModuleType,
    trades: list[Any],
    costs: Any | None = None,
    **kwargs: Any,
) -> Any:
    return bt.run_backtest(tuple(trades), costs if costs is not None else _costs(bt), **kwargs)


def test_look_ahead_bar_is_rejected() -> None:
    bt = _bt()
    opened = _T0 + timedelta(days=1)
    trade = bt.BacktestTrade(
        opened_at=opened,
        known_at=opened,  # not earlier than signal time
        pnl_r=Decimal("1.0"),
        source="price",
    )
    with pytest.raises(ValueError, match="look-ahead"):
        _run(bt, [trade])


def test_known_at_must_be_utc() -> None:
    bt = _bt()
    opened = _T0 + timedelta(days=1)
    trade = bt.BacktestTrade(
        opened_at=opened,
        known_at=datetime(2020, 1, 1),  # noqa: DTZ001 — naive on purpose
        pnl_r=Decimal("1.0"),
        source="price",
    )
    with pytest.raises(ValueError, match="UTC"):
        _run(bt, [trade])


def test_missing_cost_is_data_unavailable() -> None:
    bt = _bt()
    trades = [_trade(bt, i=i) for i in range(MIN_VALIDATE + 10)]
    costs = bt.CostSet(spread=None, slippage=Decimal("0.05"), commission=Decimal("0.02"))
    got = _run(bt, trades, costs)
    assert got.label == DATA_UNAVAILABLE
    assert got.historical_win_probability == NOT_VALIDATED


def test_costs_apply_on_every_trade() -> None:
    bt = _bt()
    n = MIN_VALIDATE + 20
    trades = [_trade(bt, i=i, pnl_r="2.0") for i in range(n)]
    gross = _run(bt, trades, _costs(bt, spread="0", slippage="0", commission="0"))
    net = _run(bt, trades, _costs(bt, spread="0.1", slippage="0.05", commission="0.02"))
    assert net.mean_r_validate < gross.mean_r_validate
    assert gross.mean_r_validate - net.mean_r_validate > Decimal("0")


def test_split_is_sixty_twenty_twenty() -> None:
    bt = _bt()
    n = 500
    trades = [_trade(bt, i=i) for i in range(n)]
    got = _run(bt, trades)
    assert got.split == (Decimal("0.6"), Decimal("0.2"), Decimal("0.2"))
    assert got.n_build + got.n_validate + got.n_holdout == n
    assert got.n_build == 300
    assert got.n_validate == 100
    assert got.n_holdout == 100


def test_holdout_is_not_used_for_tune() -> None:
    bt = _bt()
    n = 500
    trades = [_trade(bt, i=i, pnl_r="1.0" if i < 400 else "100.0") for i in range(n)]
    got = _run(bt, trades)
    assert got.mean_r_validate != Decimal("100.0")
    assert got.holdout_untouched is True


def test_under_100_validate_trades_is_insufficient() -> None:
    bt = _bt()
    trades = [_trade(bt, i=i) for i in range(99)]
    got = _run(bt, trades)
    assert got.label == INSUFFICIENT
    assert got.historical_win_probability == NOT_VALIDATED


def test_blank_pass_thresholds_cannot_be_passed() -> None:
    bt = _bt()
    trades = [_trade(bt, i=i, pnl_r="2.0") for i in range(500)]
    got = _run(bt, trades, pass_thresholds=None)
    assert got.label != PASSED
    assert got.label in {INSUFFICIENT, FAILED, DATA_UNAVAILABLE}


def test_walk_forward_one_window_only_is_failed() -> None:
    bt = _bt()
    trades = [_trade(bt, i=i, pnl_r="1.0") for i in range(500)]
    got = _run(bt, trades, walk_forward=True, windows=1)
    assert got.label == FAILED
    assert got.historical_win_probability == NOT_VALIDATED


def test_news_model_trades_are_not_backtested() -> None:
    bt = _bt()
    trades = [_trade(bt, i=i, source="news_model") for i in range(MIN_VALIDATE + 10)]
    with pytest.raises(ValueError, match="news"):
        _run(bt, trades)


def test_result_labels_are_the_named_three() -> None:
    bt = _bt()
    assert {PASSED, FAILED, INSUFFICIENT} <= set(bt.RESULT_LABELS)


def test_section_five_gates_can_pass() -> None:
    bt = _bt()
    trades = [_trade(bt, i=i, pnl_r="1.0") for i in range(1200)]
    got = _run(bt, trades, pass_thresholds=bt.PassThresholds())
    assert got.label == PASSED
    assert got.historical_win_probability == NOT_VALIDATED


def test_section_five_weak_expectancy_fails() -> None:
    bt = _bt()
    trades = [_trade(bt, i=i, pnl_r="0.2") for i in range(1200)]
    got = _run(bt, trades, pass_thresholds=bt.PassThresholds())
    assert got.label == FAILED


def test_win_probability_stays_not_validated() -> None:
    bt = _bt()
    trades = [_trade(bt, i=i) for i in range(MIN_VALIDATE + 10)]
    got = _run(bt, trades)
    assert got.historical_win_probability == NOT_VALIDATED
