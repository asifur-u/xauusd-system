"""BEA NIPA releases for GDP, PCE, and Core PCE. No key stores no number."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import datetime, timedelta
from decimal import Decimal, InvalidOperation
from typing import Protocol
from urllib.parse import urlencode

import httpx
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_none

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
SOURCE = "BEA"
IMPACT = "CRITICAL"
HOST = "https://apps.bea.gov/api/data"
_HOST = "apps.bea.gov"
_SCALE = Decimal("0.00001")
_MAX = Decimal("9999999999999.99999")

# Official description after the "Table n.n.n. " prefix. Table ids come from the API.
_DESCRIPTION: dict[str, str] = {
    "GDP": "gross domestic product",
    "PCE": "personal consumption expenditures",
    "Core PCE": "personal consumption expenditures excluding food and energy",
}
INDICATORS: tuple[str, ...] = tuple(_DESCRIPTION)


@dataclass(frozen=True, slots=True)
class ReleaseRead:
    name: str
    table_name: str | None
    period_label: str | None
    value: Decimal | None
    forecast: Decimal | None
    status: str
    known_at: datetime


def read_releases(
    env: Mapping[str, str],
    known_at: datetime,
    fetch: Callable[[str], Mapping[str, object]] | None = None,
) -> tuple[ReleaseRead, ...]:
    """Read three CRITICAL indicators. A missing key does not call the network."""
    _require_utc(known_at)
    key = env.get("BEA_API_KEY", "").strip()
    if not key:
        return tuple(_unavailable(name, known_at) for name in INDICATORS)
    getter = fetch if fetch is not None else fetch_bea
    try:
        catalog = getter(_tables_url(key))
    except Exception:  # noqa: BLE001  # an API error stores nothing
        return tuple(_unavailable(name, known_at) for name in INDICATORS)
    tables = _param_values(catalog)
    rows: list[ReleaseRead] = []
    for name in INDICATORS:
        matches = [row for row in tables if _description_matches(row.get("Description"), name)]
        if len(matches) != 1:
            rows.append(_unavailable(name, known_at))
            continue
        table_name = matches[0].get("TableName")
        if not isinstance(table_name, str) or not table_name.strip():
            rows.append(_unavailable(name, known_at))
            continue
        try:
            payload = getter(_data_url(key, table_name.strip()))
        except Exception:  # noqa: BLE001
            rows.append(_unavailable(name, known_at))
            continue
        rows.append(parse_release(name, table_name.strip(), payload, known_at))
    return tuple(rows)


def parse_release(
    name: str,
    table_name: str,
    payload: Mapping[str, object],
    known_at: datetime,
) -> ReleaseRead:
    """Latest line whose description is that indicator. A blank value stores nothing."""
    _require_utc(known_at)
    target = _DESCRIPTION[name]
    points = [
        row
        for row in _data_rows(payload)
        if _line_matches(row.get("LineDescription"), target)
        and isinstance(row.get("TimePeriod"), str)
        and isinstance(row.get("DataValue"), str)
    ]
    if not points:
        return _unavailable(name, known_at)
    latest = max(points, key=lambda row: str(row["TimePeriod"]))
    value = _decimal(str(latest["DataValue"]))
    forecast = _optional_decimal(latest.get("Forecast"))
    period = str(latest["TimePeriod"])
    if value is None:
        return ReleaseRead(name, table_name, period, None, forecast, DATA_UNAVAILABLE, known_at)
    return ReleaseRead(name, table_name, period, value, forecast, "RELEASED", known_at)


def surprise(actual: Decimal | None, forecast: Decimal | None) -> Decimal | None:
    """Actual minus forecast. Either side missing means no surprise."""
    if actual is None or forecast is None:
        return None
    return actual - forecast


def _tables_url(api_key: str) -> str:
    query = urlencode(
        {
            "UserID": api_key,
            "method": "GetParameterValues",
            "datasetname": "NIPA",
            "ParameterName": "TableName",
            "ResultFormat": "JSON",
        }
    )
    return f"{HOST}?{query}"


def _data_url(api_key: str, table_name: str) -> str:
    query = urlencode(
        {
            "UserID": api_key,
            "method": "GetData",
            "datasetname": "NIPA",
            "TableName": table_name,
            "Frequency": "Q",
            "Year": "X",
            "ResultFormat": "JSON",
        }
    )
    return f"{HOST}?{query}"


def fetch_bea(url: str) -> dict[str, object]:
    """GET one BEA URL on apps.bea.gov. Retries HTTP and OS errors."""
    if not url.startswith(f"{HOST}?"):
        raise ValueError("unofficial host")

    @retry(
        retry=retry_if_exception_type((httpx.HTTPError, OSError)),
        stop=stop_after_attempt(3),
        wait=wait_none(),
        reraise=True,
    )
    def _once() -> dict[str, object]:
        with httpx.Client(timeout=20.0, follow_redirects=True) as client:
            response = client.get(url)
            response.raise_for_status()
            if response.url.host != _HOST:
                raise ValueError("unofficial host")
            parsed = response.json()
        if not isinstance(parsed, dict):
            raise ValueError("BEA payload is not an object")
        return parsed

    return _once()


def _param_values(payload: Mapping[str, object]) -> list[Mapping[str, object]]:
    bea = payload.get("BEAAPI")
    if not isinstance(bea, Mapping):
        return []
    results = bea.get("Results")
    if not isinstance(results, Mapping):
        return []
    rows = results.get("ParamValue")
    if not isinstance(rows, list):
        return []
    return [row for row in rows if isinstance(row, Mapping)]


def _data_rows(payload: Mapping[str, object]) -> list[Mapping[str, object]]:
    bea = payload.get("BEAAPI")
    if not isinstance(bea, Mapping):
        return []
    results = bea.get("Results")
    if not isinstance(results, Mapping):
        return []
    rows = results.get("Data")
    if not isinstance(rows, list):
        return []
    return [row for row in rows if isinstance(row, Mapping)]


def _description_matches(description: object, name: str) -> bool:
    if not isinstance(description, str):
        return False
    text = description.strip()
    prefix, _, rest = text.partition(". ")
    if prefix.lower().startswith("table ") and rest:
        text = rest
    return text.casefold() == _DESCRIPTION[name]


def _line_matches(description: object, target: str) -> bool:
    return isinstance(description, str) and description.strip().casefold() == target


def _decimal(text: str) -> Decimal | None:
    cleaned = text.strip().replace(",", "")
    if cleaned in {"", ".", "(NA)", "NA"}:
        return None
    try:
        value = Decimal(cleaned)
    except InvalidOperation:
        return None
    if not value.is_finite():
        return None
    try:
        fitted = value.quantize(_SCALE)
    except InvalidOperation:
        return None
    if fitted != value or abs(value) > _MAX:
        return None
    return value


def _optional_decimal(raw: object) -> Decimal | None:
    if not isinstance(raw, str):
        return None
    return _decimal(raw)


def _unavailable(name: str, known_at: datetime) -> ReleaseRead:
    return ReleaseRead(name, None, None, None, None, DATA_UNAVAILABLE, known_at)


def _require_utc(known_at: datetime) -> None:
    offset = known_at.utcoffset()
    if offset is None or offset != timedelta(0):
        raise ValueError("known_at must be UTC")


class ReleaseExecutor(Protocol):
    def execute(self, sql: str, params: tuple[object, ...]) -> None: ...


EVENT_SQL = """
INSERT INTO macro.economic_events (
    source, event_key, name, indicator_code, country, currency,
    impact_level, scheduled_at, period_label, source_url
) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (source, event_key) DO NOTHING
"""

RELEASE_SQL = """
INSERT INTO macro.economic_releases (
    event_id, status, unit, released_at, known_at, verification, official_url, surprise
)
SELECT id, %s, %s, %s, %s, %s, %s, %s
FROM macro.economic_events
WHERE source = %s AND event_key = %s
ON CONFLICT (event_id) DO NOTHING
"""

REVISION_SQL = """
INSERT INTO macro.release_revisions (release_id, field, value, revision_no, source, known_at)
SELECT r.id, 'ACTUAL', %s, 1, %s, %s
FROM macro.economic_releases AS r
JOIN macro.economic_events AS e ON e.id = r.event_id
WHERE e.source = %s AND e.event_key = %s
ON CONFLICT (release_id, field, revision_no) DO NOTHING
"""


def store_releases(executor: ReleaseExecutor, reads: tuple[ReleaseRead, ...]) -> int:
    """Insert a figure only. Unavailable rows and a missing number are skipped."""
    stored = 0
    for read in reads:
        if read.value is None or read.status != "RELEASED" or read.period_label is None:
            continue
        _require_utc(read.known_at)
        event_key = read.name.replace(" ", "_")
        executor.execute(
            EVENT_SQL,
            (
                SOURCE,
                event_key,
                read.name,
                event_key,
                "US",
                "USD",
                IMPACT,
                read.known_at,
                read.period_label,
                HOST,
            ),
        )
        executor.execute(
            RELEASE_SQL,
            (
                "RELEASED",
                None,
                read.known_at,
                read.known_at,
                "SINGLE_SOURCE",
                HOST,
                surprise(read.value, read.forecast),
                SOURCE,
                event_key,
            ),
        )
        executor.execute(
            REVISION_SQL,
            (read.value, SOURCE, read.known_at, SOURCE, event_key),
        )
        stored += 1
    return stored
