"""GRAM (TON jetton) research feed. Owner must pin the contract. No keys. No order."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path
from typing import Any

import yaml

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
CONFIGURE_ME = "CONFIGURE_ME"
_ROOT = Path(__file__).resolve().parents[3]
_CONFIG = _ROOT / "config" / "config.yaml"
Transport = Callable[[str], Mapping[str, object] | None]


@dataclass(frozen=True, slots=True)
class GramTick:
    contract: str
    known_at: datetime
    price: Decimal


def pinned_contract(path: Path = _CONFIG) -> str | None:
    """Read gram.contract. Blank or CONFIGURE_ME is unset."""
    raw: Any = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        return None
    gram = raw.get("gram")
    if not isinstance(gram, dict):
        return None
    value = gram.get("contract")
    if not isinstance(value, str):
        return None
    text = value.strip()
    if not text or text == CONFIGURE_ME:
        return None
    return text


def collect_gram(
    *,
    contract: str | None,
    transport: Transport | None,
    now: datetime,
) -> GramTick | str:
    """No HTTP until the owner pins a contract. Missing tick is DATA UNAVAILABLE."""
    if now.utcoffset() != timedelta(0):
        raise ValueError("now must be timezone-aware UTC")
    if contract is None or not str(contract).strip() or str(contract).strip() == CONFIGURE_ME:
        return DATA_UNAVAILABLE
    if transport is None:
        return DATA_UNAVAILABLE
    payload = transport(str(contract).strip())
    if not payload:
        return DATA_UNAVAILABLE
    return _row(str(contract).strip(), payload, now)


def _row(contract: str, item: Mapping[str, object], now: datetime) -> GramTick | str:
    known_at = item.get("known_at")
    if not isinstance(known_at, datetime) or known_at.utcoffset() != timedelta(0):
        return DATA_UNAVAILABLE
    if known_at > now:
        return DATA_UNAVAILABLE
    try:
        price = Decimal(str(item["price"]))
    except Exception:
        return DATA_UNAVAILABLE
    if price <= 0:
        return DATA_UNAVAILABLE
    return GramTick(contract=contract, known_at=known_at, price=price)
