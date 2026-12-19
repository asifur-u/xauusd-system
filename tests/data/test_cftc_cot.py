"""Official disaggregated gold COT. Fixture excerpt only. No live HTTP."""

from datetime import UTC, datetime, timedelta, timezone
from decimal import Decimal

import httpx
import pytest

from xauusd.data.cftc_cot import DATA_UNAVAILABLE, DISAGG_URL, collect_gold_cot

NOW = datetime(2026, 12, 17, 12, 0, tzinfo=UTC)

# f_disagg.txt futures-only excerpt. Columns on this file:
# Market_and_Exchange_Names, As_of_Date_In_Form_YYMMDD, Report_Date_as_YYYY-MM-DD,
# CFTC_Contract_Market_Code, Open_Interest_All,
# Prod_Merc_Positions_Long_All, Prod_Merc_Positions_Short_All,
# Swap_Positions_Long_All, Swap__Positions_Short_All, Swap__Positions_Spread_All,
# M_Money_Positions_Long_All, M_Money_Positions_Short_All, M_Money_Positions_Spread_All,
# Other_Rept_Positions_Long_All, Other_Rept_Positions_Short_All, Other_Rept_Positions_Spread_All,
# NonRept_Positions_Long_All, NonRept_Positions_Short_All, Change_in_Open_Interest_All.
# Change_in_Open_Interest_All is not weekly_change_net. No percentile columns.
HEADER = (
    "Market_and_Exchange_Names,As_of_Date_In_Form_YYMMDD,Report_Date_as_YYYY-MM-DD,"
    "CFTC_Contract_Market_Code,Open_Interest_All,"
    "Prod_Merc_Positions_Long_All,Prod_Merc_Positions_Short_All,"
    "Swap_Positions_Long_All,Swap__Positions_Short_All,Swap__Positions_Spread_All,"
    "M_Money_Positions_Long_All,M_Money_Positions_Short_All,M_Money_Positions_Spread_All,"
    "Other_Rept_Positions_Long_All,Other_Rept_Positions_Short_All,Other_Rept_Positions_Spread_All,"
    "NonRept_Positions_Long_All,NonRept_Positions_Short_All,Change_in_Open_Interest_All"
)
GOLD = "GOLD,251209,2025-12-12,088691,100.50,10,4,20,,3,30,40,1,,2,,5,6,9"
SILVER = "SILVER,251209,2025-12-12,084691,50,1,1,1,1,1,1,1,1,1,1,1,1,1,1"
BODY = HEADER + "\n" + SILVER + "\n" + GOLD + "\n"
GROUPS = (
    "Prod_Merc_Positions",
    "Swap_Positions",
    "M_Money_Positions",
    "Other_Rept_Positions",
    "NonRept_Positions",
)


class _Db:
    def __init__(self) -> None:
        self.calls: list[tuple[str, tuple[object, ...]]] = []

    def execute(self, sql: str, params: tuple[object, ...] = ()) -> tuple[int] | None:
        self.calls.append((sql, params))
        if "cot_reports" in sql:
            return (7,)
        return None


def test_one_gold_row_stores_decimal_and_leaves_blanks_null() -> None:
    db = _Db()
    status = collect_gold_cot(db, NOW, fetch=lambda _timeout: BODY)
    assert status == "OK"
    report_sql, report = db.calls[0]
    assert "cot_reports" in report_sql
    assert report[0] == "088691"
    assert report[1] == "DISAGGREGATED"
    assert report[2].isoformat() == "2025-12-09"
    assert report[3].isoformat() == "2025-12-12"
    assert report[4] == Decimal("100.50")
    assert report[5] == DISAGG_URL
    assert report[6] == NOW
    positions = [params for sql, params in db.calls if "cot_positions" in sql]
    assert [row[1] for row in positions] == list(GROUPS)
    prod, swap, money, other, nonrept = positions
    assert prod[2:] == (Decimal("10"), Decimal("4"), None, Decimal("6"), None, None, None)
    assert swap[2] == Decimal("20")
    assert swap[3] is None
    assert swap[4] == Decimal("3")
    assert swap[5] is None
    assert other[2] is None
    assert other[3] == Decimal("2")
    assert other[4] is None
    assert nonrept[4] is None
    assert all(row[6] is None and row[7] is None and row[8] is None for row in positions)
    assert "LEGACY" not in report_sql
    assert all("LEGACY" not in params for _sql, params in db.calls)


def test_release_on_as_of_date_is_not_stored() -> None:
    same = GOLD.replace("2025-12-12", "2025-12-09")
    body = HEADER + "\n" + same + "\n"
    db = _Db()
    assert collect_gold_cot(db, NOW, fetch=lambda _timeout: body) == DATA_UNAVAILABLE
    assert db.calls == []


def test_two_gold_markets_or_none_store_nothing() -> None:
    second = GOLD.replace("088691", "088692")
    two = HEADER + "\n" + GOLD + "\n" + second + "\n"
    db = _Db()
    assert collect_gold_cot(db, NOW, fetch=lambda _timeout: two) == DATA_UNAVAILABLE
    assert db.calls == []
    empty = _Db()
    silver_only = HEADER + "\n" + SILVER
    assert collect_gold_cot(empty, NOW, fetch=lambda _timeout: silver_only) == DATA_UNAVAILABLE
    assert empty.calls == []


def test_404_and_parse_error_insert_nothing() -> None:
    request = httpx.Request("GET", DISAGG_URL)
    response = httpx.Response(404, request=request)

    def missing(_timeout: float) -> str:
        raise httpx.HTTPStatusError("missing", request=request, response=response)

    db = _Db()
    assert collect_gold_cot(db, NOW, fetch=missing) == DATA_UNAVAILABLE
    assert db.calls == []
    bad = _Db()
    assert collect_gold_cot(bad, NOW, fetch=lambda _timeout: "not-a-cot") == DATA_UNAVAILABLE
    assert bad.calls == []


def test_fetched_at_must_be_utc() -> None:
    db = _Db()
    with pytest.raises(ValueError):
        naive = datetime(2026, 12, 17, 12, 0)  # noqa: DTZ001
        collect_gold_cot(db, naive, fetch=lambda _timeout: BODY)
    offset = timezone(timedelta(hours=1))
    shifted = datetime(2026, 12, 17, 13, 0, tzinfo=offset)
    with pytest.raises(ValueError):
        collect_gold_cot(db, shifted, fetch=lambda _timeout: BODY)
    assert db.calls == []
