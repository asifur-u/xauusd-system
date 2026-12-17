"""FRED yields stay empty without a key or a real observation."""

from datetime import UTC, date, datetime
from decimal import Decimal
from pathlib import Path

import pytest

from xauusd.data.fred_yields import (
    DATA_UNAVAILABLE,
    SERIES,
    YieldRead,
    parse_latest,
    read_yields,
    store_yields,
    yield_insert,
)


def test_missing_key_does_not_fetch_or_invent_a_yield() -> None:
    def fetch(series_id: str, api_key: str) -> dict[str, object]:
        raise AssertionError(series_id or api_key)

    rows = read_yields({}, fetch)
    assert tuple(row.series_id for row in rows) == SERIES
    assert all(row.value is None and row.data_status == DATA_UNAVAILABLE for row in rows)


def test_blank_key_is_the_same_as_a_missing_key() -> None:
    rows = read_yields({"FRED_API_KEY": "  "}, lambda _series, _key: {"observations": []})
    assert all(row.data_status == DATA_UNAVAILABLE and row.value is None for row in rows)


def test_parses_a_real_observation_as_decimal() -> None:
    row = parse_latest(
        "DGS10",
        {"observations": [{"date": "2026-12-16", "value": "4.15"}]},
    )
    assert row.obs_date == date(2026, 12, 16)
    assert row.value == Decimal("4.15")
    assert row.data_status == "VERIFIED"


def test_fred_dot_is_not_a_number() -> None:
    row = parse_latest("DGS2", {"observations": [{"date": "2026-12-16", "value": "."}]})
    assert row.value is None
    assert row.data_status == DATA_UNAVAILABLE


def test_store_skips_unavailable_and_keeps_a_verified_decimal() -> None:
    known_at = datetime(2026, 12, 17, 7, 0, tzinfo=UTC)
    verified = YieldRead("DGS10", date(2026, 12, 15), Decimal("4.84"), "VERIFIED")
    missing = YieldRead("DGS2", None, None, DATA_UNAVAILABLE)
    saved: list[tuple[object, ...]] = []

    class _Exec:
        def execute(self, sql: str, params: tuple[object, ...]) -> None:
            assert "ON CONFLICT" in sql
            saved.append(params)

    stored = store_yields(_Exec(), (missing, verified), known_at)
    assert stored == 1
    assert saved == [("DGS10", date(2026, 12, 15), Decimal("4.84"), "FRED", "VERIFIED", known_at)]


def test_naive_known_at_is_rejected() -> None:
    read = YieldRead("DGS10", date(2026, 12, 15), Decimal("4.84"), "VERIFIED")
    with pytest.raises(ValueError):
        yield_insert(read, datetime(2026, 12, 17, 7, 0))  # noqa: DTZ001


def test_catalog_seed_names_the_three_series() -> None:
    sql = (
        Path(__file__).resolve().parents[2]
        / "migrations"
        / "versions"
        / "20261217_0009_yield_catalog.py"
    ).read_text(encoding="utf-8")
    for series_id in SERIES:
        assert f"'{series_id}'" in sql
    assert "ON CONFLICT (series_id) DO NOTHING" in sql
