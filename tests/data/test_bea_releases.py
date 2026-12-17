"""BEA GDP, PCE, and Core PCE. Fake bodies only."""

from datetime import UTC, datetime, timedelta, timezone
from decimal import Decimal

import pytest

from xauusd.data.bea_releases import (
    DATA_UNAVAILABLE,
    INDICATORS,
    read_releases,
    store_releases,
    surprise,
)

_KNOWN = datetime(2026, 12, 17, 12, 0, tzinfo=UTC)


def _catalog(*rows: tuple[str, str]) -> dict[str, object]:
    return {
        "BEAAPI": {
            "Results": {
                "ParamValue": [{"TableName": name, "Description": text} for name, text in rows]
            }
        }
    }


def _data(period: str, value: str, line: str, forecast: str | None = None) -> dict[str, object]:
    row: dict[str, object] = {"TimePeriod": period, "DataValue": value, "LineDescription": line}
    if forecast is not None:
        row["Forecast"] = forecast
    return {"BEAAPI": {"Results": {"Data": [row]}}}


def _urls(bodies: dict[str, dict[str, object]]):
    seen: list[str] = []

    def fetch(url: str) -> dict[str, object]:
        seen.append(url)
        for needle, body in bodies.items():
            if needle in url:
                return body
        raise OSError("down")

    return fetch, seen


def test_missing_or_blank_key_does_not_fetch() -> None:
    def fetch(url: str) -> dict[str, object]:
        raise AssertionError(url)

    for env in ({}, {"BEA_API_KEY": "  "}):
        rows = read_releases(env, _KNOWN, fetch)
        assert [row.name for row in rows] == list(INDICATORS)
        assert all(row.value is None and row.status == DATA_UNAVAILABLE for row in rows)


def test_api_error_stores_no_number() -> None:
    def fetch(url: str) -> dict[str, object]:
        raise OSError("down")

    rows = read_releases({"BEA_API_KEY": "k"}, _KNOWN, fetch)
    assert all(row.value is None and row.status == DATA_UNAVAILABLE for row in rows)
    assert store_releases(_Exec(), rows) == 0


def test_unique_descriptions_are_decimal() -> None:
    catalog = _catalog(
        ("FROM-API-1", "Table 1.1.5. Gross Domestic Product"),
        ("FROM-API-2", "Table 2.3.5. Personal Consumption Expenditures"),
        (
            "FROM-API-3",
            "Table 2.3.7. Personal Consumption Expenditures Excluding Food and Energy",
        ),
        (
            "FROM-API-4",
            "Table 1.1.1. Percent Change From Preceding Period in Real Gross Domestic Product",
        ),
    )
    fetch, seen = _urls(
        {
            "GetParameterValues": catalog,
            "FROM-API-1": _data("2026Q3", "29,123.4", "Gross domestic product"),
            "FROM-API-2": _data("2026Q3", "19.5", "Personal consumption expenditures"),
            "FROM-API-3": _data(
                "2026Q3",
                "1.25000",
                "Personal consumption expenditures excluding food and energy",
            ),
        }
    )
    rows = read_releases({"BEA_API_KEY": "k"}, _KNOWN, fetch)
    assert [(row.name, row.value, row.table_name) for row in rows] == [
        ("GDP", Decimal("29123.4"), "FROM-API-1"),
        ("PCE", Decimal("19.5"), "FROM-API-2"),
        ("Core PCE", Decimal("1.25000"), "FROM-API-3"),
    ]
    assert all(isinstance(row.value, Decimal) for row in rows)
    assert "FROM-API-4" not in "".join(seen)


def test_two_or_none_store_nothing() -> None:
    catalog = _catalog(
        ("A", "Table 1.1.5. Gross Domestic Product"),
        ("B", "Table 9.9.9. Gross Domestic Product"),
    )
    fetch, seen = _urls({"GetParameterValues": catalog})
    rows = read_releases({"BEA_API_KEY": "k"}, _KNOWN, fetch)
    assert all(row.value is None and row.table_name is None for row in rows)
    assert all("GetData" not in url for url in seen)


def test_blank_value_and_missing_forecast() -> None:
    catalog = _catalog(("T", "Gross Domestic Product"))
    fetch, _seen = _urls(
        {
            "GetParameterValues": catalog,
            "TableName=T&": _data("2026Q3", "(NA)", "Gross domestic product"),
            "TableName=T": _data("2026Q3", "(NA)", "Gross domestic product"),
        }
    )
    gdp = read_releases({"BEA_API_KEY": "k"}, _KNOWN, fetch)[0]
    assert gdp.value is None and gdp.status == DATA_UNAVAILABLE
    assert surprise(Decimal("1"), None) is None
    assert surprise(Decimal("2.0"), Decimal("1.5")) == Decimal("0.5")


def test_naive_known_at_raises() -> None:
    with pytest.raises(ValueError):
        read_releases({}, _KNOWN.replace(tzinfo=None), lambda _url: {})
    with pytest.raises(ValueError):
        read_releases({}, _KNOWN.replace(tzinfo=timezone(timedelta(hours=6))), lambda _url: {})


def test_store_inserts_actual_without_surprise_when_forecast_missing() -> None:
    catalog = _catalog(("T", "Table 1.1.5. Gross Domestic Product"))
    fetch, _seen = _urls(
        {
            "GetParameterValues": catalog,
            "TableName=T": _data("2026Q3", "1.2", "Gross domestic product"),
        }
    )
    rows = read_releases({"BEA_API_KEY": "k"}, _KNOWN, fetch)
    saved: list[tuple[str, tuple[object, ...]]] = []

    class Exec:
        def execute(self, sql: str, params: tuple[object, ...]) -> None:
            assert "UPDATE" not in sql and "DELETE" not in sql
            saved.append((sql, params))

    assert store_releases(Exec(), rows) == 1
    release_params = saved[1][1]
    assert release_params[6] is None
    assert saved[2][1][0] == Decimal("1.2")


class _Exec:
    def execute(self, sql: str, params: tuple[object, ...]) -> None:
        return None
