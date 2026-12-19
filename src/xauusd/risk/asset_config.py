"""Per-asset contract fields. Missing values are DATA UNAVAILABLE. No guessed tick."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path

import yaml

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
_CONFIG = Path("config/config.yaml")
_FIELDS = (
    "contract_size",
    "tick_value",
    "tick_size",
    "lot_step",
    "min_lot",
    "quantity",
)
PHASE1 = ("XAUUSD", "XAGUSD", "BTCUSDT", "ETHUSDT")


@dataclass(frozen=True, slots=True)
class AssetSpec:
    symbol: str
    contract_size: Decimal | None
    tick_value: Decimal | None
    tick_size: Decimal | None
    lot_step: Decimal | None
    min_lot: Decimal | None
    quantity: Decimal | None
    status: str


def load_asset(symbol: str, config_path: Path = _CONFIG) -> AssetSpec:
    """Read one Phase-1 row. Blank or missing field → DATA UNAVAILABLE."""
    raw = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    table = raw.get("assets") if isinstance(raw, dict) else None
    if not isinstance(table, dict) or symbol not in PHASE1:
        return _blank(symbol)
    row = table.get(symbol)
    if not isinstance(row, dict):
        return _blank(symbol)
    parsed: dict[str, Decimal | None] = {}
    for name in _FIELDS:
        parsed[name] = _decimal(row.get(name))
        if parsed[name] is None:
            return _blank(symbol)
    return AssetSpec(symbol=symbol, status="OK", **parsed)


def _decimal(raw: object) -> Decimal | None:
    if raw is None:
        return None
    text = str(raw).strip()
    if not text:
        return None
    try:
        value = Decimal(text)
    except Exception:
        return None
    if value <= 0:
        return None
    return value


def _blank(symbol: str) -> AssetSpec:
    return AssetSpec(
        symbol=symbol,
        contract_size=None,
        tick_value=None,
        tick_size=None,
        lot_step=None,
        min_lot=None,
        quantity=None,
        status=DATA_UNAVAILABLE,
    )
