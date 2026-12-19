"""FRED breakeven and fed funds. Fake fetch only."""

from datetime import UTC, date, datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path

import pytest

from xauusd.data.fred_macro import (
    DATA_UNAVAILABLE,
    SERIES,
    MacroRead,
    macro_insert,
    parse_latest,
    read_macro,
    store_macro,
)

_MIGRATION = (
    Path(__file__).resolve().parents[2]
    / "migrations"
    / "versions"
    / "20261217_0010_fred_macro_catalog.py"
)


def test_no_key_stores_nothing_and_does_not_fetch() -> None:
    called = False

    def fetch(series_id: str, api_key: str) -> dict[str, object]:
        nonlocal called
        called = True
        return {"observations": [{"date": "2026-12-16", "value": "2.30"}]}

    rows = read_macro({}, fetch)
    assert called is False
    assert [row.series_id for row in rows] == list(SERIES)
    assert SERIES == ("T10YIE", "DFF")
    assert all(row.value is None and row.data_status == DATA_UNAVAILABLE for row in rows)


def test_blank_key_and_fetch_error_are_unavailable() -> None:
    rows = read_macro({"FRED_API_KEY": "   "}, lambda _s, _k: {})
    assert all(row.data_status == DATA_UNAVAILABLE for row in rows)

    def boom(series_id: str, api_key: str) -> dict[str, object]:
        raise OSError("down")

    failed = read_macro({"FRED_API_KEY": "test-key"}, boom)
    assert all(row.value is None and row.data_status == DATA_UNAVAILABLE for row in failed)


def test_real_observation_is_decimal_and_verified() -> None:
    payload = {"observations": [{"date": "2026-12-16", "value": "2.3100"}]}
    row = parse_latest("T10YIE", payload)
    assert row == MacroRead("T10YIE", date(2026, 12, 16), Decimal("2.3100"), "VERIFIED")
    assert isinstance(row.value, Decimal)


def test_dot_and_unfit_numeric_are_not_stored() -> None:
    dotted = parse_latest("DFF", {"observations": [{"date": "2026-12-16", "value": "."}]})
    wide = parse_latest("DFF", {"observations": [{"date": "2026-12-16", "value": "1.23456"}]})
    huge = parse_latest("DFF", {"observations": [{"date": "2026-12-16", "value": "10000"}]})
    assert dotted.value is None and dotted.data_status == DATA_UNAVAILABLE
    assert wide.value is None and wide.data_status == DATA_UNAVAILABLE
    assert huge.value is None and huge.data_status == DATA_UNAVAILABLE


def test_store_skips_unavailable_and_keeps_verified() -> None:
    known_at = datetime(2026, 12, 17, 8, 0, tzinfo=UTC)
    verified = MacroRead("DFF", date(2026, 12, 16), Decimal("3.6400"), "VERIFIED")
    missing = MacroRead("T10YIE", None, None, DATA_UNAVAILABLE)
    saved: list[tuple[object, ...]] = []

    class _Exec:
        def execute(self, sql: str, params: tuple[object, ...]) -> None:
            assert "DATA UNAVAILABLE" not in sql
            assert "ON CONFLICT" in sql
            saved.append(params)

    assert store_macro(_Exec(), (missing, verified), known_at) == 1
    assert saved == [("DFF", verified.obs_date, Decimal("3.6400"), "FRED", "VERIFIED", known_at)]


def test_future_observation_is_not_stored() -> None:
    known_at = datetime(2026, 12, 19, 8, 0, tzinfo=UTC)
    future = MacroRead("DFF", date(2028, 1, 1), Decimal("4.0000"), "VERIFIED")
    assert macro_insert(future, known_at) is None


def test_known_at_must_be_utc() -> None:
    read = MacroRead("T10YIE", date(2026, 12, 16), Decimal("2.30"), "VERIFIED")
    with pytest.raises(ValueError):
        macro_insert(read, datetime(2026, 12, 17, 8, 0))  # noqa: DTZ001
    with pytest.raises(ValueError):
        macro_insert(read, datetime(2026, 12, 17, 8, 0, tzinfo=timezone(timedelta(hours=6))))
    row = macro_insert(read, datetime(2026, 12, 17, 8, 0, tzinfo=UTC))
    assert row is not None
    assert row[-1].utcoffset() == timedelta(0)


def test_catalog_adds_only_breakeven_and_fed_funds() -> None:
    sql = _MIGRATION.read_text(encoding="utf-8")
    assert "20261217_0009" in sql
    assert "'T10YIE', '10-Year Breakeven Inflation Rate'" in sql
    assert "'DFF', 'Federal Funds Effective Rate'" in sql
    assert "ON CONFLICT (series_id) DO NOTHING" in sql
    down = sql.split("_DOWNGRADE_SQL", 1)[1]
    assert "'T10YIE'" in down and "'DFF'" in down
    assert "DFII10" not in down
    assert "order_send" not in sql
