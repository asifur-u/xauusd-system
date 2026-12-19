"""FRED T10YIE and DFF. A missing key is not a number. DFII10 stays in fred_yields."""

from __future__ import annotations

import json
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation
from typing import Protocol
from urllib.parse import urlencode
from urllib.request import urlopen

SERIES: tuple[str, ...] = ("T10YIE", "DFF")
DATA_UNAVAILABLE = "DATA UNAVAILABLE"
VERIFIED = "VERIFIED"
SOURCE = "FRED"
_URL = "https://api.stlouisfed.org/fred/series/observations"
_ATTEMPTS = 3
_TIMEOUT_S = 20
_SCALE = Decimal("0.0001")
_MAX = Decimal("9999.9999")


@dataclass(frozen=True, slots=True)
class MacroRead:
    series_id: str
    obs_date: date | None
    value: Decimal | None
    data_status: str


def read_macro(
    env: Mapping[str, str],
    fetch: Callable[[str, str], Mapping[str, object]] | None = None,
) -> tuple[MacroRead, ...]:
    """Read breakeven and fed funds. No key means unavailable rows and no HTTP."""
    key = env.get("FRED_API_KEY", "").strip()
    if not key:
        return tuple(_unavailable(series_id) for series_id in SERIES)
    getter = fetch if fetch is not None else fetch_fred
    rows: list[MacroRead] = []
    for series_id in SERIES:
        try:
            payload = getter(series_id, key)
        except Exception:  # noqa: BLE001  # a fetch error stores nothing
            rows.append(_unavailable(series_id))
            continue
        rows.append(parse_latest(series_id, payload))
    return tuple(rows)


def parse_latest(series_id: str, payload: Mapping[str, object]) -> MacroRead:
    """Newest observation. A dot, a blank, or a value outside numeric(8, 4) is skipped."""
    rows = payload.get("observations")
    if not isinstance(rows, list) or not rows:
        return _unavailable(series_id)
    row = rows[0]
    if not isinstance(row, Mapping):
        return _unavailable(series_id)
    raw_date = row.get("date")
    raw_value = row.get("value")
    if not isinstance(raw_date, str) or not isinstance(raw_value, str):
        return _unavailable(series_id)
    try:
        obs_date = date.fromisoformat(raw_date)
    except ValueError:
        return _unavailable(series_id)
    text = raw_value.strip()
    if text in {"", "."}:
        return MacroRead(series_id, obs_date, None, DATA_UNAVAILABLE)
    try:
        value = Decimal(text)
    except InvalidOperation:
        return MacroRead(series_id, obs_date, None, DATA_UNAVAILABLE)
    if not _fits_numeric_8_4(value):
        return MacroRead(series_id, obs_date, None, DATA_UNAVAILABLE)
    return MacroRead(series_id, obs_date, value, VERIFIED)


def fetch_fred(series_id: str, api_key: str) -> dict[str, object]:
    """GET one FRED series with retries. Errors become an empty payload."""
    query = urlencode(
        {
            "series_id": series_id,
            "api_key": api_key,
            "file_type": "json",
            "sort_order": "desc",
            "limit": "1",
        }
    )
    url = f"{_URL}?{query}"
    raw: bytes | None = None
    for _attempt in range(_ATTEMPTS):
        try:
            with urlopen(url, timeout=_TIMEOUT_S) as response:  # noqa: S310  # nosec B310
                raw = response.read()
            break
        except OSError:
            raw = None
    if raw is None:
        return {}
    try:
        parsed = json.loads(raw)
    except ValueError:
        return {}
    if not isinstance(parsed, dict):
        return {}
    return parsed


def _fits_numeric_8_4(value: Decimal) -> bool:
    if not value.is_finite():
        return False
    try:
        fitted = value.quantize(_SCALE)
    except InvalidOperation:
        return False
    return fitted == value and abs(value) <= _MAX


def _unavailable(series_id: str) -> MacroRead:
    return MacroRead(series_id, None, None, DATA_UNAVAILABLE)


INSERT_SQL = """
INSERT INTO macro.yields (series_id, obs_date, value, source, data_status, known_at)
VALUES (%s, %s, %s, %s, %s, %s)
ON CONFLICT (series_id, obs_date) DO NOTHING
"""


class MacroExecutor(Protocol):
    def execute(self, sql: str, params: tuple[object, ...]) -> None: ...


def store_macro(executor: MacroExecutor, reads: tuple[MacroRead, ...], known_at: datetime) -> int:
    """Insert only verified rows that already fit numeric(8, 4)."""
    stored = 0
    for read in reads:
        row = macro_insert(read, known_at)
        if row is None:
            continue
        executor.execute(INSERT_SQL, row)
        stored += 1
    return stored


def macro_insert(
    read: MacroRead, known_at: datetime
) -> tuple[str, date, Decimal, str, str, datetime] | None:
    """Return an insert row only for a real verified observation."""
    offset = known_at.utcoffset()
    if offset is None or offset != timedelta(0):
        raise ValueError("known_at must be UTC")
    if read.value is None or read.obs_date is None or read.data_status != VERIFIED:
        return None
    if read.series_id not in SERIES or not _fits_numeric_8_4(read.value):
        return None
    if read.obs_date > known_at.date():
        return None
    return (read.series_id, read.obs_date, read.value, SOURCE, VERIFIED, known_at)
