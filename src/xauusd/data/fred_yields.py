"""FRED yields for DGS2, DGS10, and DFII10. A missing key is not a number."""

from __future__ import annotations

import json
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from typing import Protocol
from urllib.parse import urlencode
from urllib.request import urlopen

SERIES: tuple[str, ...] = ("DGS2", "DGS10", "DFII10")
DATA_UNAVAILABLE = "DATA UNAVAILABLE"
VERIFIED = "VERIFIED"
SOURCE = "FRED"
_URL = "https://api.stlouisfed.org/fred/series/observations"


@dataclass(frozen=True, slots=True)
class YieldRead:
    series_id: str
    obs_date: date | None
    value: Decimal | None
    data_status: str


def read_yields(
    env: Mapping[str, str],
    fetch: Callable[[str, str], Mapping[str, object]] | None = None,
) -> tuple[YieldRead, ...]:
    """Read the three series. No key means three unavailable rows and no HTTP."""
    key = env.get("FRED_API_KEY", "").strip()
    if not key:
        return tuple(_unavailable(series_id) for series_id in SERIES)
    getter = fetch if fetch is not None else fetch_fred
    return tuple(parse_latest(series_id, getter(series_id, key)) for series_id in SERIES)


def parse_latest(series_id: str, payload: Mapping[str, object]) -> YieldRead:
    """Take the newest observation. A dot or a blank value is not a yield."""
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
        return YieldRead(series_id, obs_date, None, DATA_UNAVAILABLE)
    try:
        value = Decimal(text)
    except InvalidOperation:
        return YieldRead(series_id, obs_date, None, DATA_UNAVAILABLE)
    return YieldRead(series_id, obs_date, value, VERIFIED)


def fetch_fred(series_id: str, api_key: str) -> dict[str, object]:
    """GET one FRED series. Errors become an empty payload. The key is not returned."""
    query = urlencode(
        {
            "series_id": series_id,
            "api_key": api_key,
            "file_type": "json",
            "sort_order": "desc",
            "limit": "1",
        }
    )
    try:
        with urlopen(f"{_URL}?{query}", timeout=20) as response:  # noqa: S310  # nosec B310
            raw = response.read()
    except OSError:
        return {}
    try:
        parsed = json.loads(raw)
    except ValueError:
        return {}
    if not isinstance(parsed, dict):
        return {}
    return parsed


def _unavailable(series_id: str) -> YieldRead:
    return YieldRead(series_id, None, None, DATA_UNAVAILABLE)


INSERT_SQL = """
INSERT INTO macro.yields (series_id, obs_date, value, source, data_status, known_at)
VALUES (%s, %s, %s, %s, %s, %s)
ON CONFLICT (series_id, obs_date) DO NOTHING
"""


class YieldExecutor(Protocol):
    def execute(self, sql: str, params: tuple[object, ...]) -> None: ...


def store_yields(executor: YieldExecutor, reads: tuple[YieldRead, ...], known_at: datetime) -> int:
    """Insert only verified yields. Unavailable rows are skipped."""
    stored = 0
    for read in reads:
        row = yield_insert(read, known_at)
        if row is None:
            continue
        executor.execute(INSERT_SQL, row)
        stored += 1
    return stored


def yield_insert(
    read: YieldRead, known_at: datetime
) -> tuple[str, date, Decimal, str, str, datetime] | None:
    """Return an insert row only for a real verified yield. Nothing else is stored."""
    if known_at.tzinfo is None:
        raise ValueError("known_at must be UTC")
    if read.value is None or read.obs_date is None or read.data_status != VERIFIED:
        return None
    if read.series_id not in SERIES:
        return None
    return (read.series_id, read.obs_date, read.value, SOURCE, VERIFIED, known_at)
