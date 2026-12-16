"""One hourly report to the whitelist. Fake post. Token stays out of output."""

from decimal import Decimal

from xauusd.delivery.report import ReportDraft, send_hourly_report

_CHAT = 1001
_ALLOW = frozenset({_CHAT})
_TOKEN = "live-report-token"  # noqa: S105
_SECTIONS = (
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
)


def _draft(**overrides: object) -> ReportDraft:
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


class _Posts:
    def __init__(self) -> None:
        self.calls: list[tuple[str, int, str]] = []

    def __call__(self, token: str, chat_id: int, text: str) -> None:
        self.calls.append((token, chat_id, text))


def test_hourly_text_sections_and_missing_field(capsys: object) -> None:
    post = _Posts()
    text, sent = send_hourly_report(
        _draft(news=None),
        token=_TOKEN,
        chat_id=_CHAT,
        whitelist=_ALLOW,
        key="hour-2026-12-16T09",
        post=post,
    )
    assert sent is True
    for label in _SECTIONS:
        assert label in text
    assert text.endswith("Historical Win Probability: NOT VALIDATED")
    assert "C. News: DATA UNAVAILABLE" in text
    assert post.calls == [(_TOKEN, _CHAT, text)]
    captured = capsys.readouterr()  # type: ignore[attr-defined]
    assert _TOKEN not in captured.out
    assert _TOKEN not in captured.err


def test_no_token_or_outside_chat_sends_nothing() -> None:
    post = _Posts()
    text, sent = send_hourly_report(
        _draft(macro=None),
        token=None,
        chat_id=_CHAT,
        whitelist=_ALLOW,
        key="hour-missing-token",
        post=post,
    )
    assert sent is False
    assert "A. Macro: DATA UNAVAILABLE" in text
    assert text.endswith("Historical Win Probability: NOT VALIDATED")
    _, sent_chat = send_hourly_report(
        _draft(),
        token=_TOKEN,
        chat_id=9,
        whitelist=_ALLOW,
        key="hour-outside",
        post=post,
    )
    assert sent_chat is False
    assert post.calls == []


def test_same_dedupe_key_sends_once() -> None:
    post = _Posts()
    text, first = send_hourly_report(
        _draft(),
        token=_TOKEN,
        chat_id=_CHAT,
        whitelist=_ALLOW,
        key="hour-once",
        post=post,
    )
    _again, second = send_hourly_report(
        _draft(),
        token=_TOKEN,
        chat_id=_CHAT,
        whitelist=_ALLOW,
        key="hour-once",
        post=post,
    )
    assert first is True
    assert second is False
    assert _again.endswith("Historical Win Probability: NOT VALIDATED")
    assert post.calls == [(_TOKEN, _CHAT, text)]
