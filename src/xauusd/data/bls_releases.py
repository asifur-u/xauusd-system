"""Official BLS CPI, core CPI, unemployment, and nonfarm payroll.

A missing key or a bad read stores no number. The timeseries payload has no forecast.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from decimal import Decimal, InvalidOperation
from typing import Protocol

import httpx
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_none

HOST = "https://api.bls.gov/publicAPI/v2/timeseries/data/"
SOURCE = "BLS"
IMPACT = "CRITICAL"
DATA_UNAVAILABLE = "DATA UNAVAILABLE"
RELEASED = "RELEASED"
SERIES: tuple[tuple[str, str], ...] = (
    ("CUUR0000SA0", "CPI"),
    ("CUUR0000SA0L1E", "Core CPI"),
    ("LNS14000000", "Unemployment"),
    ("CES0000000001", "Nonfarm payroll"),
)
_NAMES = dict(SERIES)
_SCALE = Decimal("0.00001")
_MAX = Decimal("9999999999999.99999")
_ATTEMPTS = 3

INSERT_EVENT = """
INSERT INTO macro.economic_events (
    source, event_key, name, indicator_code, country, currency,
    impact_level, scheduled_at, period_label, source_url
) VALUES ('BLS', %s, %s, %s, 'US', NULL, 'CRITICAL', %s, %s, %s)
ON CONFLICT (source, event_key) DO NOTHING
RETURNING id
""".strip()

SELECT_EVENT = """
SELECT id FROM macro.economic_events
WHERE source = 'BLS' AND event_key = %s
""".strip()

INSERT_RELEASE = """
INSERT INTO macro.economic_releases (
    event_id, status, unit, released_at, known_at, verification,
    verified_at, official_url, surprise, surprise_z
) VALUES (%s, 'RELEASED', NULL, NULL, %s, 'SINGLE_SOURCE', %s, %s, %s, %s)
ON CONFLICT (event_id) DO NOTHING
RETURNING id
""".strip()

SELECT_RELEASE = """
SELECT id FROM macro.economic_releases WHERE event_id = %s
""".strip()

SELECT_LATEST_ACTUAL = """
SELECT revision_no, value FROM macro.release_revisions
WHERE release_id = %s AND field = 'ACTUAL' AND source = 'BLS'
ORDER BY revision_no DESC
LIMIT 1
""".strip()

INSERT_ACTUAL = """
INSERT INTO macro.release_revisions (
    release_id, field, value, revision_no, source, known_at
) VALUES (%s, 'ACTUAL', %s, %s, 'BLS', %s)
ON CONFLICT (release_id, field, revision_no) DO NOTHING
RETURNING id
""".strip()

UPDATE_RELEASE = """
UPDATE macro.economic_releases
SET status = 'REVISED'
WHERE id = %s AND status = 'RELEASED'
""".strip()


class BlsError(Exception):
    """BLS call failed. The message never includes the API key."""


class ReleaseStore(Protocol):
    def fetch(self, sql: str, params: tuple[object, ...]) -> list[tuple[object, ...]]: ...


@dataclass(frozen=True, slots=True)
class ReleaseRead:
    series_id: str
    name: str
    status: str
    impact_level: str
    source: str
    event_key: str | None
    period_label: str | None
    scheduled_at: datetime | None
    value: Decimal | None
    source_url: str


def read_releases(
    env: Mapping[str, str],
    known_at: datetime,
    fetch: Callable[[str], Mapping[str, object]] | None = None,
) -> tuple[ReleaseRead, ...]:
    """Read the four series. No key or any error is DATA UNAVAILABLE and does not fetch."""
    _require_utc(known_at)
    key = env.get("BLS_API_KEY", "").strip()
    if not key:
        return _unavailable_all()
    getter = fetch if fetch is not None else _bound_fetch(known_at)
    try:
        payload = getter(key)
    except Exception:  # noqa: BLE001  # a failed read stores nothing
        return _unavailable_all()
    if not isinstance(payload, Mapping):
        return _unavailable_all()
    return parse_body(payload)


def parse_body(payload: Mapping[str, object]) -> tuple[ReleaseRead, ...]:
    """Map official points. A blank or a dot is not an ACTUAL. Unknown series are ignored."""
    found: dict[str, list[ReleaseRead]] = {series_id: [] for series_id, _name in SERIES}
    for item in _series_items(payload):
        series_id = item.get("seriesID")
        if not isinstance(series_id, str) or series_id not in _NAMES:
            continue
        data = item.get("data")
        if not isinstance(data, list):
            continue
        for point in data:
            read = _point(series_id, point)
            if read is not None:
                found[series_id].append(read)
    rows: list[ReleaseRead] = []
    for series_id, name in SERIES:
        points = found[series_id]
        if not points:
            rows.append(_unavailable(series_id, name))
            continue
        points.sort(key=lambda row: row.event_key or "")
        rows.extend(reversed(points))
    return tuple(rows)


def release_surprise(actual: Decimal | None, forecast: Decimal | None) -> Decimal | None:
    """Actual minus forecast. Missing either side is not a number."""
    if actual is None or forecast is None:
        return None
    return actual - forecast


def store_releases(store: ReleaseStore, reads: tuple[ReleaseRead, ...], known_at: datetime) -> int:
    """Insert events, releases, and append-only ACTUAL rows. No forecast is written."""
    _require_utc(known_at)
    stored = 0
    for read in reads:
        if _storable(read) and read.value is not None and _append_actual(store, read, known_at):
            stored += 1
    return stored


def fetch_bls(
    api_key: str,
    now: datetime,
    *,
    timeout_s: float = 20.0,
    client: httpx.Client | None = None,
) -> dict[str, object]:
    """POST the four series. Retries timeouts. Errors do not include the key."""
    _require_utc(now)
    if timeout_s <= 0:
        raise ValueError("timeout_s must be positive")
    if not api_key.strip():
        raise ValueError("BLS key is missing")
    body: dict[str, object] = {
        "seriesid": [series_id for series_id, _name in SERIES],
        "startyear": str(now.year - 1),
        "endyear": str(now.year),
        "registrationkey": api_key,
    }
    owns = client is None
    http = client if client is not None else httpx.Client(timeout=timeout_s, follow_redirects=False)
    try:
        return _post_json(http, body)
    finally:
        if owns:
            http.close()


def _bound_fetch(known_at: datetime) -> Callable[[str], dict[str, object]]:
    def _get(api_key: str) -> dict[str, object]:
        return fetch_bls(api_key, known_at)

    return _get


def _post_json(http: httpx.Client, body: dict[str, object]) -> dict[str, object]:
    @retry(
        retry=retry_if_exception_type((httpx.HTTPError, OSError)),
        stop=stop_after_attempt(_ATTEMPTS),
        wait=wait_none(),
        reraise=True,
    )
    def _once() -> dict[str, object]:
        response = http.post(HOST, json=body)
        response.raise_for_status()
        if response.url.host != "api.bls.gov":
            raise ValueError("unofficial host")
        parsed: object = response.json()
        if not isinstance(parsed, dict):
            raise ValueError("BLS response was not an object")
        return {str(key): value for key, value in parsed.items()}

    try:
        return _once()
    except (httpx.HTTPError, OSError, ValueError):
        raise BlsError("BLS request failed") from None


def _storable(read: ReleaseRead) -> bool:
    return (
        read.value is not None
        and read.status == RELEASED
        and read.series_id in _NAMES
        and read.impact_level == IMPACT
        and read.source == SOURCE
        and read.event_key is not None
        and read.scheduled_at is not None
        and read.period_label is not None
        and _fits(read.value)
    )


def _append_actual(store: ReleaseStore, read: ReleaseRead, known_at: datetime) -> bool:
    if read.value is None or read.event_key is None:
        return False
    event_id = _event_id(store, read)
    release_id = _release_id(store, event_id, read, known_at)
    rows = store.fetch(SELECT_LATEST_ACTUAL, (release_id,))
    revision_no = 1
    if rows:
        current = _revision(rows[0])
        if current is None:
            raise ValueError("revision row is not a decimal")
        number, previous = current
        if previous == read.value:
            return False
        revision_no = number + 1
    inserted = store.fetch(INSERT_ACTUAL, (release_id, read.value, revision_no, known_at))
    if not inserted:
        return False
    if revision_no > 1:
        store.fetch(UPDATE_RELEASE, (release_id,))
    return True


def _event_id(store: ReleaseStore, read: ReleaseRead) -> int:
    params = (
        read.event_key,
        read.name,
        read.series_id,
        read.scheduled_at,
        read.period_label,
        read.source_url,
    )
    found = _one_id(store.fetch(INSERT_EVENT, params))
    if found is None:
        found = _one_id(store.fetch(SELECT_EVENT, (read.event_key,)))
    if found is None:
        raise ValueError("event id missing")
    return found


def _release_id(store: ReleaseStore, event_id: int, read: ReleaseRead, known_at: datetime) -> int:
    surprise = release_surprise(read.value, None)
    params = (event_id, known_at, known_at, read.source_url, surprise, None)
    found = _one_id(store.fetch(INSERT_RELEASE, params))
    if found is None:
        found = _one_id(store.fetch(SELECT_RELEASE, (event_id,)))
    if found is None:
        raise ValueError("release id missing")
    return found


def _series_items(payload: Mapping[str, object]) -> list[Mapping[str, object]]:
    results = payload.get("Results", payload.get("results"))
    if not isinstance(results, Mapping):
        return []
    series = results.get("series")
    if not isinstance(series, list):
        return []
    return [item for item in series if isinstance(item, Mapping)]


def _point(series_id: str, point: object) -> ReleaseRead | None:
    if not isinstance(point, Mapping):
        return None
    year = _year(point.get("year"))
    period = point.get("period")
    if year is None or not isinstance(period, str):
        return None
    scheduled = _period_start(year, period)
    value = _figure(point.get("value"))
    if scheduled is None or value is None:
        return None
    label_raw = point.get("periodName")
    if isinstance(label_raw, str) and label_raw.strip():
        label = f"{label_raw.strip()} {year}"
    else:
        label = f"{year} {period}"
    return ReleaseRead(
        series_id=series_id,
        name=_NAMES[series_id],
        status=RELEASED,
        impact_level=IMPACT,
        source=SOURCE,
        event_key=f"{series_id}:{year}:{period}",
        period_label=label,
        scheduled_at=scheduled,
        value=value,
        source_url=f"{HOST}{series_id}",
    )


def _figure(raw: object) -> Decimal | None:
    if not isinstance(raw, str):
        return None
    text = raw.strip()
    if text in {"", "."}:
        return None
    try:
        value = Decimal(text)
    except InvalidOperation:
        return None
    if not _fits(value):
        return None
    return value


def _fits(value: Decimal) -> bool:
    if not value.is_finite():
        return False
    try:
        fitted = value.quantize(_SCALE)
    except InvalidOperation:
        return False
    return fitted == value and abs(value) <= _MAX


def _year(raw: object) -> int | None:
    if not isinstance(raw, str) or len(raw) != 4 or not raw.isdigit():
        return None
    year = int(raw)
    if not 1 <= year <= 9999:
        return None
    return year


def _period_start(year: int, period: str) -> datetime | None:
    if len(period) != 3 or period[0] != "M" or not period[1:].isdigit():
        return None
    month = int(period[1:])
    if not 1 <= month <= 12:
        return None
    return datetime(year, month, 1, tzinfo=UTC)


def _unavailable_all() -> tuple[ReleaseRead, ...]:
    return tuple(_unavailable(series_id, name) for series_id, name in SERIES)


def _unavailable(series_id: str, name: str) -> ReleaseRead:
    return ReleaseRead(
        series_id=series_id,
        name=name,
        status=DATA_UNAVAILABLE,
        impact_level=IMPACT,
        source=SOURCE,
        event_key=None,
        period_label=None,
        scheduled_at=None,
        value=None,
        source_url=f"{HOST}{series_id}",
    )


def _require_utc(known_at: datetime) -> None:
    offset = known_at.utcoffset()
    if offset is None or offset != timedelta(0):
        raise ValueError("known_at must be UTC")


def _one_id(rows: list[tuple[object, ...]]) -> int | None:
    if len(rows) != 1 or len(rows[0]) != 1:
        return None
    value = rows[0][0]
    if isinstance(value, bool) or not isinstance(value, int):
        return None
    return value


def _revision(row: tuple[object, ...]) -> tuple[int, Decimal] | None:
    if len(row) != 2:
        return None
    number, value = row
    if isinstance(number, bool) or not isinstance(number, int):
        return None
    parsed = value if isinstance(value, Decimal) else _figure(value)
    if parsed is None:
        return None
    return number, parsed
