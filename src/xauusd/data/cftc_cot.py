"""Official CFTC disaggregated futures COT. GOLD only. No other host."""

from __future__ import annotations

import csv
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation
from io import StringIO
from typing import Protocol

import httpx
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_none

DATA_UNAVAILABLE = "DATA UNAVAILABLE"
DISAGG_URL = "https://www.cftc.gov/dea/newcot/f_disagg.txt"
REPORT_TYPE = "DISAGGREGATED"
_HOST = "www.cftc.gov"
_SCALE = Decimal("0.01")
_MAX = Decimal("9999999999999999.99")
_SIDES = (
    ("_Long_All", "long"),
    ("_Short_All", "short"),
    ("_Spread_All", "spread"),
)

_REPORT_SQL = """
INSERT INTO macro.cot_reports (
    market_code, report_type, as_of_date, release_date,
    open_interest, source_url, fetched_at
) VALUES (%s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (market_code, report_type, as_of_date) DO NOTHING
RETURNING id
"""

_POSITION_SQL = """
INSERT INTO macro.cot_positions (
    report_id, trader_category, long_contracts, short_contracts,
    spread_contracts, net_contracts, weekly_change_net,
    percentile_3y, percentile_5y
) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
"""


class CotExecutor(Protocol):
    def execute(self, sql: str, params: tuple[object, ...] = ()) -> tuple[int] | None: ...


@dataclass(frozen=True, slots=True)
class _Position:
    trader_category: str
    long_contracts: Decimal | None
    short_contracts: Decimal | None
    spread_contracts: Decimal | None
    net_contracts: Decimal | None


@dataclass(frozen=True, slots=True)
class _GoldCot:
    market_code: str
    as_of_date: date
    release_date: date
    open_interest: Decimal | None
    positions: tuple[_Position, ...]


def collect_gold_cot(
    executor: CotExecutor,
    fetched_at: datetime,
    fetch: Callable[[float], str] | None = None,
    timeout_s: float = 20.0,
) -> str:
    """Store one GOLD disaggregated row. A bad file inserts nothing."""
    _require_utc(fetched_at)
    getter = fetch if fetch is not None else fetch_disagg
    try:
        body = getter(timeout_s)
    except Exception:  # noqa: BLE001  # 404 or transport error stores nothing
        return DATA_UNAVAILABLE
    parsed = parse_gold(body)
    if parsed is None:
        return DATA_UNAVAILABLE
    _insert(executor, parsed, fetched_at)
    return "OK"


@retry(
    retry=retry_if_exception_type((httpx.HTTPError, OSError)),
    stop=stop_after_attempt(3),
    wait=wait_none(),
    reraise=True,
)
def fetch_disagg(timeout_s: float) -> str:
    """GET f_disagg.txt with a timeout. Another host is refused."""
    if timeout_s <= 0:
        raise ValueError("timeout_s must be positive")
    with httpx.Client(timeout=timeout_s, follow_redirects=True) as client:
        response = client.get(DISAGG_URL)
        response.raise_for_status()
        if response.url.host != _HOST:
            raise ValueError("unofficial host")
        return response.text


def parse_gold(body: str) -> _GoldCot | None:
    """Keep the single market whose name is GOLD. Else store nothing."""
    try:
        reader = csv.DictReader(StringIO(body))
        fieldnames = reader.fieldnames
        if not fieldnames:
            return None
        groups = _groups(fieldnames)
        if not groups:
            return None
        gold = [row for row in reader if _is_gold(row.get("Market_and_Exchange_Names"))]
        if len(gold) != 1:
            return None
        return _gold_row(gold[0], groups)
    except (csv.Error, KeyError, ValueError):
        return None


def _require_utc(fetched_at: datetime) -> None:
    offset = fetched_at.utcoffset()
    if offset is None or offset != timedelta(0):
        raise ValueError("fetched_at must be UTC")
    if fetched_at.tzinfo is None:
        raise ValueError("fetched_at must be UTC")


def _is_gold(name: object) -> bool:
    if not isinstance(name, str):
        return False
    head = name.strip().split(" - ", 1)[0].strip()
    return head == "GOLD"


def _groups(fieldnames: Sequence[str]) -> dict[str, dict[str, str]]:
    found: dict[str, dict[str, str]] = {}
    for column in fieldnames:
        if column.startswith("Change_in_"):
            continue
        for suffix, side in _SIDES:
            if not column.endswith(suffix):
                continue
            stem = column[: -len(suffix)].replace("__", "_")
            if stem.startswith("Tot_Rept") or not stem:
                break
            found.setdefault(stem, {})[side] = column
            break
    ordered = {name: sides for name, sides in found.items() if "long" in sides or "short" in sides}
    return ordered


def _gold_row(row: dict[str, str | None], groups: dict[str, dict[str, str]]) -> _GoldCot | None:
    market_code = (row.get("CFTC_Contract_Market_Code") or "").strip()
    as_of_text = (row.get("As_of_Date_In_Form_YYMMDD") or "").strip()
    release_text = (row.get("Report_Date_as_YYYY-MM-DD") or "").strip()
    if not market_code or not as_of_text or not release_text:
        return None
    positions = tuple(_position(name, sides, row) for name, sides in groups.items())
    as_of_date = _yymmdd(as_of_text)
    release_date = date.fromisoformat(release_text)
    if release_date <= as_of_date:
        return None
    return _GoldCot(
        market_code=market_code,
        as_of_date=as_of_date,
        release_date=release_date,
        open_interest=_cell(row.get("Open_Interest_All")),
        positions=positions,
    )


def _position(name: str, sides: dict[str, str], row: dict[str, str | None]) -> _Position:
    long_contracts = _cell(row.get(sides["long"])) if "long" in sides else None
    short_contracts = _cell(row.get(sides["short"])) if "short" in sides else None
    spread_contracts = _cell(row.get(sides["spread"])) if "spread" in sides else None
    net = None
    if long_contracts is not None and short_contracts is not None:
        net = long_contracts - short_contracts
    return _Position(name, long_contracts, short_contracts, spread_contracts, net)


def _cell(raw: str | None) -> Decimal | None:
    if raw is None:
        return None
    text = raw.strip()
    if text == "":
        return None
    try:
        value = Decimal(text)
    except InvalidOperation as exc:
        raise ValueError("contract is not numeric") from exc
    if not value.is_finite():
        raise ValueError("contract is not numeric")
    fitted = value.quantize(_SCALE)
    if fitted != value or abs(value) > _MAX:
        raise ValueError("contract does not fit numeric(18, 2)")
    return value


def _yymmdd(text: str) -> date:
    if len(text) != 6 or not text.isdigit():
        raise ValueError("as_of_date")
    year = int(text[:2])
    year += 2000 if year < 70 else 1900
    return date(year, int(text[2:4]), int(text[4:6]))


def _insert(executor: CotExecutor, parsed: _GoldCot, fetched_at: datetime) -> None:
    report = (
        parsed.market_code,
        REPORT_TYPE,
        parsed.as_of_date,
        parsed.release_date,
        parsed.open_interest,
        DISAGG_URL,
        fetched_at,
    )
    found = executor.execute(_REPORT_SQL, report)
    if found is None:
        return
    report_id = found[0]
    for position in parsed.positions:
        executor.execute(
            _POSITION_SQL,
            (
                report_id,
                position.trader_category,
                position.long_contracts,
                position.short_contracts,
                position.spread_contracts,
                position.net_contracts,
                None,
                None,
                None,
            ),
        )
