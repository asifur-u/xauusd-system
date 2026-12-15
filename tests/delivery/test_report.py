"""Hourly report and instant-signal text. No network."""

from datetime import UTC, datetime, timedelta, timezone
from decimal import Decimal

from xauusd.delivery.report import InstantSignal, ReportDraft, render_hourly, render_instant
from xauusd.delivery.telegram import deliver_once, publish_once

UTC_PLUS_6 = timezone(timedelta(hours=6))


def _hourly(**overrides: object) -> ReportDraft:
    base = ReportDraft(
        decision="NO TRADE",
        status="WATCH",
        score=Decimal("72"),
        data_health="LIVE",
        macro="rates flat",
        fundamental="demand steady",
        news="quiet",
        institutional="balanced",
        technical="range",
        scores="72",
        position_and_risk="flat",
        model_views="aligned",
        philosophy_checks="pass",
        next_update="2026-12-16T09:00:00Z",
        model_key="present",
    )
    return ReportDraft(**{**base.__dict__, **overrides})


def test_hourly_has_decision_status_score_health_and_sections() -> None:
    text = render_hourly(_hourly())
    for label in (
        "Decision: NO TRADE",
        "Status: WATCH",
        "Score: 72",
        "Data health: LIVE",
        "A. Macro",
        "B. Fundamental",
        "C. News",
        "D. Institutional",
        "E. Technical",
        "F. Scores",
        "G. Position and risk",
        "H. Model views",
        "I. Philosophy checks",
        "J. Next update",
    ):
        assert label in text
    assert text.endswith("Historical Win Probability: NOT VALIDATED")


def test_missing_hourly_fields_are_data_unavailable() -> None:
    text = render_hourly(
        _hourly(macro=None, score=None, data_health=None),
    )
    assert "Score: DATA UNAVAILABLE" in text
    assert "Data health: DATA UNAVAILABLE" in text
    assert "A. Macro: DATA UNAVAILABLE" in text


def test_no_model_key_marks_views_unavailable() -> None:
    text = render_hourly(_hourly(model_key=None, model_views="secret opinion"))
    assert "H. Model views: unavailable" in text
    assert "secret opinion" not in text


def test_instant_fields_and_expiry_in_utc_and_plus_6() -> None:
    expires = datetime(2026, 12, 16, 8, 0, tzinfo=UTC)
    text = render_instant(
        InstantSignal(
            signal_id="sig-1",
            direction="LONG",
            score=Decimal("81"),
            entry_zone="4320-4324",
            stop_loss=Decimal("4310.5"),
            take_profit=Decimal("4340"),
            reward_risk=Decimal("2.0"),
            lot=Decimal("0.02"),
            invalidation="close below 4310",
            expires_at=expires,
        )
    )
    for label in (
        "Id: sig-1",
        "Direction: LONG",
        "Score: 81",
        "Entry zone: 4320-4324",
        "SL: 4310.5",
        "TP: 4340",
        "R:R: 2.0",
        "Lot: 0.02",
        "Invalidation: close below 4310",
        "Expiry UTC: 2026-12-16 08:00 UTC",
        "Expiry UTC+6: 2026-12-16 14:00 UTC+6",
    ):
        assert label in text
    assert text.endswith("Historical Win Probability: NOT VALIDATED")
    assert expires.astimezone(UTC_PLUS_6).hour == 14


def test_publish_requires_token_and_sends_once() -> None:
    sent: list[str] = []
    body = render_instant(
        InstantSignal(
            signal_id="sig-2",
            direction="SHORT",
            score=Decimal("70"),
            entry_zone="4400-4402",
            stop_loss=Decimal("4410"),
            take_profit=Decimal("4380"),
            reward_risk=Decimal("2"),
            lot=Decimal("0.01"),
            invalidation="close above 4410",
            expires_at=datetime(2026, 12, 16, 9, 0, tzinfo=UTC),
        )
    )
    assert publish_once(None, "sig-2|ACTIVE|instant", body, sent.append) is False
    assert sent == []
    assert publish_once("token", "sig-2|ACTIVE|instant", body, sent.append) is True
    assert publish_once("token", "sig-2|ACTIVE|instant", body, sent.append) is False
    assert sent == [body]


def test_publish_and_deliver_share_one_key() -> None:
    sent: list[str] = []
    key = "sig-shared|ACTIVE|instant"
    assert publish_once("token", key, "hourly", sent.append) is True
    assert deliver_once(key, sent.append) is False
    assert sent == ["hourly"]
