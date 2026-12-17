"""BLS CPI, core CPI, unemployment, and payroll. Fake body only."""

import json
from datetime import UTC, datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path

import httpx
import pytest

from xauusd.data.bls_releases import (
    DATA_UNAVAILABLE,
    HOST,
    IMPACT,
    INSERT_ACTUAL,
    INSERT_EVENT,
    INSERT_RELEASE,
    RELEASED,
    SELECT_EVENT,
    SELECT_LATEST_ACTUAL,
    SELECT_RELEASE,
    SERIES,
    SOURCE,
    UPDATE_RELEASE,
    BlsError,
    ReleaseRead,
    fetch_bls,
    parse_body,
    read_releases,
    release_surprise,
    store_releases,
)

NOW = datetime(2026, 12, 17, 8, 0, tzinfo=UTC)
MODULE = Path(__file__).resolve().parents[2] / "src" / "xauusd" / "data" / "bls_releases.py"
KEY = "super-secret"


class MemoryStore:
    def __init__(self) -> None:
        self.events: dict[str, int] = {}
        self.event_rows: list[tuple[object, ...]] = []
        self.releases: dict[int, dict[str, object]] = {}
        self.revisions: list[tuple[object, ...]] = []
        self.calls: list[str] = []
        self._seq = 1

    def fetch(self, sql: str, params: tuple[object, ...]) -> list[tuple[object, ...]]:
        self.calls.append(sql)
        if sql == INSERT_EVENT:
            event_key = params[0]
            assert isinstance(event_key, str)
            if event_key in self.events:
                return []
            event_id = self._seq
            self._seq += 1
            self.events[event_key] = event_id
            self.event_rows.append(params)
            return [(event_id,)]
        if sql == SELECT_EVENT:
            event_key = params[0]
            assert isinstance(event_key, str)
            found = self.events.get(event_key)
            return [] if found is None else [(found,)]
        if sql == INSERT_RELEASE:
            event_id = params[0]
            assert isinstance(event_id, int)
            if any(row["event_id"] == event_id for row in self.releases.values()):
                return []
            release_id = self._seq
            self._seq += 1
            self.releases[release_id] = {
                "event_id": event_id,
                "status": "RELEASED",
                "surprise": params[4],
                "surprise_z": params[5],
            }
            return [(release_id,)]
        if sql == SELECT_RELEASE:
            event_id = params[0]
            for release_id, row in self.releases.items():
                if row["event_id"] == event_id:
                    return [(release_id,)]
            return []
        if sql == SELECT_LATEST_ACTUAL:
            release_id = params[0]
            rows = [row for row in self.revisions if row[0] == release_id]
            if not rows:
                return []
            latest = max(rows, key=lambda row: int(row[2]) if isinstance(row[2], int) else 0)
            return [(latest[2], latest[1])]
        if sql == INSERT_ACTUAL:
            release_id, _value, revision_no, _known = params
            if any(row[0] == release_id and row[2] == revision_no for row in self.revisions):
                return []
            self.revisions.append(params)
            revision_id = self._seq
            self._seq += 1
            return [(revision_id,)]
        if sql == UPDATE_RELEASE:
            release_id = params[0]
            assert isinstance(release_id, int)
            self.releases[release_id]["status"] = "REVISED"
            return []
        raise AssertionError(sql)


def _body(*points: tuple[str, str, str, str]) -> dict[str, object]:
    grouped: dict[str, list[dict[str, str]]] = {}
    for series_id, year, period, value in points:
        grouped.setdefault(series_id, []).append(
            {"year": year, "period": period, "periodName": "November", "value": value}
        )
    series = [{"seriesID": series_id, "data": data} for series_id, data in grouped.items()]
    return {"status": "REQUEST_SUCCEEDED", "Results": {"series": series}}


def test_missing_or_blank_key_does_not_fetch_or_insert() -> None:
    called = False

    def fetch(_api_key: str) -> dict[str, object]:
        nonlocal called
        called = True
        return _body(("CUUR0000SA0", "2026", "M11", "324.122"))

    store = MemoryStore()
    for env in ({}, {"BLS_API_KEY": "  "}):
        rows = read_releases(env, NOW, fetch)
        assert store_releases(store, rows, NOW) == 0
    assert called is False
    assert store.calls == []
    assert [row.series_id for row in rows] == [series_id for series_id, _name in SERIES]
    assert all(row.status == DATA_UNAVAILABLE and row.value is None for row in rows)
    assert all(row.impact_level == IMPACT and row.source == SOURCE for row in rows)


def test_fetch_error_is_unavailable_and_hides_the_key() -> None:
    def boom(api_key: str) -> dict[str, object]:
        raise OSError(api_key)

    rows = read_releases({"BLS_API_KEY": KEY}, NOW, boom)
    assert all(row.status == DATA_UNAVAILABLE and row.value is None for row in rows)
    assert all(KEY not in row.status and KEY not in row.source_url for row in rows)


def test_real_figure_is_decimal_and_dot_or_blank_inserts_no_actual() -> None:
    payload = _body(
        ("CUUR0000SA0", "2026", "M11", "324.122"),
        ("CUUR0000SA0", "2026", "M12", "."),
        ("CUUR0000SA0", "2026", "M10", " "),
        ("LNS14000000", "2026", "M11", "4.6"),
        ("CES0000000001", "2026", "M11", "1.234567"),
        ("NOT_A_SERIES", "2026", "M11", "9"),
    )
    rows = parse_body(payload)
    stored_ids = [row.series_id for row in rows if row.value is not None]
    assert stored_ids == ["CUUR0000SA0", "LNS14000000"]
    cpi = rows[0]
    assert cpi == ReleaseRead(
        "CUUR0000SA0",
        "CPI",
        RELEASED,
        IMPACT,
        SOURCE,
        "CUUR0000SA0:2026:M11",
        "November 2026",
        datetime(2026, 11, 1, tzinfo=UTC),
        Decimal("324.122"),
        f"{HOST}CUUR0000SA0",
    )
    assert isinstance(cpi.value, Decimal)
    assert all(row.series_id != "NOT_A_SERIES" for row in rows)
    missing = [row for row in rows if row.series_id == "CUUR0000SA0L1E"]
    assert len(missing) == 1 and missing[0].status == DATA_UNAVAILABLE
    store = MemoryStore()
    assert store_releases(store, rows, NOW) == 2
    assert [row[1] for row in store.revisions] == [Decimal("324.122"), Decimal("4.6")]
    assert all(call != UPDATE_RELEASE for call in store.calls)
    assert "ACTUAL" in INSERT_ACTUAL
    assert "FORECAST" not in MODULE.read_text(encoding="utf-8")
    assert "PREVIOUS" not in MODULE.read_text(encoding="utf-8")


def test_no_forecast_means_no_surprise() -> None:
    assert release_surprise(Decimal("3.0"), None) is None
    assert release_surprise(None, Decimal("2.5")) is None
    assert release_surprise(Decimal("3.0"), Decimal("2.5")) == Decimal("0.5")
    rows = parse_body(_body(("CUUR0000SA0L1E", "2026", "M11", "327.1")))
    store = MemoryStore()
    assert store_releases(store, rows, NOW) == 1
    release = next(iter(store.releases.values()))
    assert release["surprise"] is None
    assert release["surprise_z"] is None
    assert "NULL" not in INSERT_RELEASE or release["surprise"] is None


def test_known_at_must_be_utc() -> None:
    rows = parse_body(_body(("CES0000000001", "2026", "M11", "158432")))
    naive = datetime(2026, 12, 17, 8, 0)  # noqa: DTZ001
    shifted = datetime(2026, 12, 17, 8, 0, tzinfo=timezone(timedelta(hours=6)))
    store = MemoryStore()
    with pytest.raises(ValueError):
        store_releases(store, rows, naive)
    assert store.calls == []
    with pytest.raises(ValueError):
        read_releases({"BLS_API_KEY": KEY}, shifted, lambda _key: {})


def test_changed_value_appends_a_revision() -> None:
    store = MemoryStore()
    first = parse_body(_body(("CUUR0000SA0", "2026", "M11", "324.122")))
    second = parse_body(_body(("CUUR0000SA0", "2026", "M11", "324.122")))
    third = parse_body(_body(("CUUR0000SA0", "2026", "M11", "324.200")))
    assert store_releases(store, first, NOW) == 1
    assert store_releases(store, second, NOW) == 0
    assert store_releases(store, third, NOW) == 1
    assert [row[1:] for row in store.revisions] == [
        (Decimal("324.122"), 1, NOW),
        (Decimal("324.200"), 2, NOW),
    ]
    assert store.releases[next(iter(store.releases))]["status"] == "REVISED"
    assert "UPDATE macro.release_revisions" not in "\n".join(store.calls)
    assert store.calls.count(UPDATE_RELEASE) == 1


def test_http_error_hides_the_key_and_retries() -> None:
    attempts = {"n": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        attempts["n"] += 1
        body = json.loads(request.content.decode())
        assert body["registrationkey"] == KEY
        assert body["seriesid"] == [series_id for series_id, _name in SERIES]
        assert body["startyear"] == "2025"
        assert body["endyear"] == "2026"
        assert KEY.encode() not in str(request.url).encode()
        assert request.url.host == "api.bls.gov"
        return httpx.Response(500, text=KEY)

    client = httpx.Client(transport=httpx.MockTransport(handler))
    with pytest.raises(BlsError) as caught:
        fetch_bls(KEY, NOW, client=client)
    assert attempts["n"] == 3
    assert KEY not in str(caught.value)
    assert caught.value.__cause__ is None
    assert HOST == "https://api.bls.gov/publicAPI/v2/timeseries/data/"


def test_source_lists_only_the_four_series() -> None:
    text = MODULE.read_text(encoding="utf-8")
    assert [series_id for series_id, _name in SERIES] == [
        "CUUR0000SA0",
        "CUUR0000SA0L1E",
        "LNS14000000",
        "CES0000000001",
    ]
    lowered = text.lower()
    for banned in ("jolts", "claim", "bea", "order_send", "buy", "sell"):
        assert banned not in lowered
    assert "'CRITICAL'" in text
    assert "order_send" not in text
