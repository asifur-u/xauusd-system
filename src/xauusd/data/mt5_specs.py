"""Read-only MT5 contract fields. No credentials. No order."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Protocol

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
SYMBOLS = ("XAUUSD", "XAGUSD")
_FIELDS = (
    ("contract_size", "trade_contract_size"),
    ("tick_size", "trade_tick_size"),
    ("tick_value", "trade_tick_value"),
    ("min_lot", "volume_min"),
    ("lot_step", "volume_step"),
)


class SpecTerminal(Protocol):
    def initialize(self) -> bool: ...

    def shutdown(self) -> None: ...

    def symbol_select(self, symbol: str, enable: bool) -> bool: ...

    def symbol_info(self, symbol: str) -> object: ...


@dataclass(frozen=True, slots=True)
class SymbolSpec:
    symbol: str
    contract_size: Decimal | str
    tick_size: Decimal | str
    tick_value: Decimal | str
    min_lot: Decimal | str
    lot_step: Decimal | str
    status: str


def read_specs(terminal: SpecTerminal) -> tuple[SymbolSpec, ...]:
    """Printable rows. Login, password, and server are never copied."""
    if not terminal.initialize():
        return tuple(_blank(symbol) for symbol in SYMBOLS)
    try:
        return tuple(_one(terminal, symbol) for symbol in SYMBOLS)
    finally:
        terminal.shutdown()


def format_specs(rows: tuple[SymbolSpec, ...]) -> str:
    lines = []
    for row in rows:
        lines.append(
            f"{row.symbol} contract_size={row.contract_size} "
            f"tick_size={row.tick_size} tick_value={row.tick_value} "
            f"min_lot={row.min_lot} lot_step={row.lot_step} status={row.status}"
        )
    return "\n".join(lines)


def _one(terminal: SpecTerminal, symbol: str) -> SymbolSpec:
    if not terminal.symbol_select(symbol, True):
        return _blank(symbol)
    info = terminal.symbol_info(symbol)
    if info is None:
        return _blank(symbol)
    values: dict[str, Decimal] = {}
    for name, attr in _FIELDS:
        value = _decimal(getattr(info, attr, None))
        if value is None:
            return _blank(symbol)
        values[name] = value
    return SymbolSpec(
        symbol=symbol,
        contract_size=values["contract_size"],
        tick_size=values["tick_size"],
        tick_value=values["tick_value"],
        min_lot=values["min_lot"],
        lot_step=values["lot_step"],
        status="OK",
    )


def _decimal(raw: object) -> Decimal | None:
    if isinstance(raw, bool) or raw is None:
        return None
    try:
        value = Decimal(str(raw))
    except Exception:
        return None
    if not value.is_finite() or value <= 0:
        return None
    return value


def _blank(symbol: str) -> SymbolSpec:
    gap = DATA_UNAVAILABLE
    return SymbolSpec(symbol, gap, gap, gap, gap, gap, gap)
