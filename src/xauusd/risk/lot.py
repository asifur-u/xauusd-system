"""Deterministic lot size. Manual trading only. See ADR-0002."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import ROUND_DOWN, Decimal
from enum import StrEnum
from pathlib import Path

import yaml

_CONFIG = Path("config/config.yaml")


class LotStatus(StrEnum):
    OK = "OK"
    NO_TRADE = "NO_TRADE"
    RISK_LOCK = "RISK_LOCK"


class RiskLimitError(ValueError):
    """risk_percent is above the configured per-trade cap."""


@dataclass(frozen=True, slots=True)
class LotResult:
    status: LotStatus
    lot: Decimal
    reason: str
    risk_amount: Decimal
    loss_per_lot: Decimal


def risk_caps(config_path: Path = _CONFIG) -> tuple[Decimal, Decimal]:
    """Return (per_trade, daily) as fractions of equity."""
    raw = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    risk = raw["risk"]
    hundred = Decimal(100)
    return (
        Decimal(str(risk["per_trade_pct"])) / hundred,
        Decimal(str(risk["daily_pct"])) / hundred,
    )


def _require_decimal(values: tuple[Decimal, ...]) -> None:
    if any(not isinstance(value, Decimal) for value in values):
        raise TypeError("lot_size arguments must be Decimal")
    if any(not value.is_finite() for value in values):
        raise ValueError("lot_size arguments must be finite")


def _floor_step(value: Decimal, step: Decimal) -> Decimal:
    return (value / step).to_integral_value(rounding=ROUND_DOWN) * step


def lot_size(
    equity: Decimal,
    risk_percent: Decimal,
    entry: Decimal,
    stop_loss: Decimal,
    tick_value: Decimal,
    tick_size: Decimal,
    lot_step: Decimal,
    min_lot: Decimal,
    max_lot: Decimal,
    spread: Decimal,
    expected_slippage: Decimal,
    commission_per_lot: Decimal,
    daily_risk_used: Decimal,
    *,
    config_path: Path = _CONFIG,
) -> LotResult:
    """Size so loss at the stop is at most equity * risk_percent."""
    _require_decimal(
        (
            equity,
            risk_percent,
            entry,
            stop_loss,
            tick_value,
            tick_size,
            lot_step,
            min_lot,
            max_lot,
            spread,
            expected_slippage,
            commission_per_lot,
            daily_risk_used,
        )
    )
    per_trade_cap, daily_cap = risk_caps(config_path)
    if risk_percent > per_trade_cap:
        raise RiskLimitError("risk_percent exceeds per-trade cap")
    if stop_loss == entry:
        raise ValueError("stop loss equals entry; loss per lot is undefined")
    if equity <= 0 or risk_percent < 0 or tick_value <= 0 or min_lot < 0 or max_lot < 0:
        raise ValueError("equity, tick_value, and lots must be in range")
    if tick_size <= 0 or lot_step <= 0:
        raise ValueError("tick_size and lot_step must be positive")
    if spread < 0 or expected_slippage < 0 or commission_per_lot < 0 or daily_risk_used < 0:
        raise ValueError("costs and daily_risk_used must be non-negative")

    risk_amount = equity * risk_percent
    distance = abs(entry - stop_loss) + spread + expected_slippage
    loss_per_lot = distance / tick_size * tick_value + commission_per_lot
    if loss_per_lot <= 0:
        raise ValueError("loss_per_lot must be positive")

    remaining = daily_cap - daily_risk_used
    if remaining <= 0:
        return LotResult(LotStatus.RISK_LOCK, Decimal(0), "RISK_LOCK", risk_amount, loss_per_lot)
    if risk_percent > remaining:
        return LotResult(LotStatus.NO_TRADE, Decimal(0), "DAILY_LIMIT", risk_amount, loss_per_lot)

    floored = _floor_step(risk_amount / loss_per_lot, lot_step)
    if floored > max_lot:
        floored = _floor_step(max_lot, lot_step)
    if floored < min_lot:
        return LotResult(LotStatus.NO_TRADE, Decimal(0), "BELOW_MIN_LOT", risk_amount, loss_per_lot)
    return LotResult(LotStatus.OK, floored, "", risk_amount, loss_per_lot)
