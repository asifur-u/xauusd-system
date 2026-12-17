"""FRED yields stay empty without a key or a real observation."""

from datetime import date
from decimal import Decimal

from xauusd.data.fred_yields import DATA_UNAVAILABLE, SERIES, parse_latest, read_yields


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
