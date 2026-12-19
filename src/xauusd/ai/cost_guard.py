"""Stop model calls when the UTC-day spend is at the configured cap. No keys logged."""

from __future__ import annotations

from datetime import datetime, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

import yaml

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
CONFIGURE_ME = "CONFIGURE_ME"
_ROOT = Path(__file__).resolve().parents[3]
_CONFIG = _ROOT / "config" / "config.yaml"


def daily_cap_usd(path: Path = _CONFIG) -> Decimal | None:
    """Read ai.daily_cap_usd. Blank or CONFIGURE_ME is unset."""
    raw: Any = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        return None
    ai = raw.get("ai")
    if not isinstance(ai, dict):
        return None
    value = ai.get("daily_cap_usd")
    if value is None or isinstance(value, bool):
        return None
    text = str(value).strip()
    if not text or text == CONFIGURE_ME:
        return None
    try:
        cap = Decimal(text)
    except InvalidOperation:
        return None
    if cap <= 0:
        return None
    return cap


def allow_call(
    *,
    spent_usd: Decimal,
    cap_usd: Decimal | None,
    now: datetime,
    proposed_usd: Decimal = Decimal(0),
) -> bool | str:
    """Unset cap is DATA UNAVAILABLE. Spent plus the next call must stay under cap."""
    if now.utcoffset() != timedelta(0):
        raise ValueError("now must be timezone-aware UTC")
    if cap_usd is None:
        return DATA_UNAVAILABLE
    if spent_usd < 0 or proposed_usd < 0:
        return DATA_UNAVAILABLE
    if not spent_usd.is_finite() or not proposed_usd.is_finite() or not cap_usd.is_finite():
        return DATA_UNAVAILABLE
    return spent_usd + proposed_usd < cap_usd
