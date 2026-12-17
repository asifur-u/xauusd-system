"""Local hourly command. Same UTC hour is stored. No network."""

from collections.abc import Iterator
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

import pytest

from xauusd.delivery import telegram
from xauusd.delivery.report import (
    _dxy_bid,
    build_draft,
    flags_from_config,
    load_seen,
    main,
    render_hourly,
    run_once,
    save_seen,
)


@pytest.fixture(autouse=True)
def _keep_telegram_dedupe() -> Iterator[None]:
    before = set(telegram._sent)
    telegram._sent.clear()
    yield
    telegram._sent.clear()
    telegram._sent.update(before)


_NOW = datetime(2026, 12, 16, 8, 10, tzinfo=UTC)
_TOKEN = "local-token"  # noqa: S105


class _Posts:
    def __init__(self) -> None:
        self.calls = 0

    def __call__(self, token: str, chat_id: int, text: str) -> None:
        self.calls += 1


def test_same_utc_hour_file_sends_once(tmp_path: Path, monkeypatch: object) -> None:
    path = tmp_path / "hourly-sent.txt"
    monkeypatch.setattr("xauusd.delivery.report._SEEN_PATH", path)  # type: ignore[attr-defined]
    post = _Posts()
    seen = load_seen(path)
    kwargs = {
        "paused": False,
        "enabled": True,
        "price_status": "LIVE",
        "token": _TOKEN,
        "chat_id": 7,
        "whitelist": frozenset({7}),
        "post": post,
    }
    text, first = run_once(_NOW, seen, **kwargs)  # type: ignore[arg-type]
    save_seen(seen, path)
    again, second = run_once(_NOW, load_seen(path), **kwargs)  # type: ignore[arg-type]
    assert first is True
    assert second is False
    assert again == ""
    assert post.calls == 1
    assert "A. Macro" in text
    assert text.endswith("Historical Win Probability: NOT VALIDATED")


def test_admin_force_sends_again_in_the_same_hour(tmp_path: Path, monkeypatch: object) -> None:
    path = tmp_path / "hourly-sent.txt"
    monkeypatch.setattr("xauusd.delivery.report._SEEN_PATH", path)  # type: ignore[attr-defined]
    post = _Posts()
    kwargs = {
        "paused": False,
        "enabled": True,
        "price_status": "LIVE",
        "token": _TOKEN,
        "chat_id": 7,
        "whitelist": frozenset({7}),
        "post": post,
    }
    _, first = run_once(_NOW, load_seen(path), **kwargs)  # type: ignore[arg-type]
    save_seen(load_seen(path) | {"hour-2026-12-16T08"}, path)
    text, second = run_once(_NOW, load_seen(path), force=True, **kwargs)  # type: ignore[arg-type]
    assert first is True
    assert second is True
    assert post.calls == 2
    assert "Historical Win Probability: NOT VALIDATED" in text
    assert "hour-2026-12-16T08|manual" not in load_seen(path)


def test_pause_or_disabled_sends_nothing() -> None:
    post = _Posts()
    for paused, enabled in ((True, True), (False, False)):
        text, sent = run_once(
            _NOW,
            set(),
            paused=paused,
            enabled=enabled,
            price_status="LIVE",
            token=_TOKEN,
            chat_id=7,
            whitelist=frozenset({7}),
            post=post,
        )
        assert text == ""
        assert sent is False
    assert post.calls == 0


def test_flags_follow_config(tmp_path: Path) -> None:
    path = tmp_path / "config.yaml"
    path.write_text("ops:\n  pause: true\nschedule:\n  hourly_report: false\n", encoding="utf-8")
    assert flags_from_config(path) == (True, False)


def test_price_age_sets_watch_or_blocked() -> None:
    live = build_draft(paused=False, price_status="LIVE", now=_NOW)
    verified = build_draft(paused=False, price_status="VERIFIED", now=_NOW)
    stale = build_draft(paused=False, price_status="STALE", now=_NOW)
    paused = build_draft(paused=True, price_status="LIVE", now=_NOW)
    missing = build_draft(paused=False, price_status=None, now=_NOW)
    assert live.decision == verified.decision == "NO TRADE"
    assert live.status == verified.status == "WATCH"
    assert stale.status == paused.status == missing.status == "BLOCKED"
    text = render_hourly(missing)
    assert "Data health: DATA UNAVAILABLE" in text
    assert "Status: BLOCKED" in text
    for secret in ("bid", "ask", "balance", "equity", "password", "login", "server"):
        assert secret not in text.lower()


def test_main_without_token_prints_report(
    monkeypatch: object,
    tmp_path: Path,
    capsys: object,
) -> None:
    monkeypatch.setattr("xauusd.delivery.report.load_seen", lambda path=None: set())  # type: ignore[attr-defined]
    monkeypatch.setattr("xauusd.delivery.report.save_seen", lambda seen, path=None: None)  # type: ignore[attr-defined]
    monkeypatch.setattr("xauusd.delivery.report.flags_from_config", lambda path=None: (False, True))  # type: ignore[attr-defined]
    monkeypatch.setattr(
        "xauusd.delivery.report._price_status",
        lambda now, symbol="XAUUSD": None,  # type: ignore[attr-defined]
    )
    monkeypatch.delenv("TELEGRAM_BOT_TOKEN", raising=False)  # type: ignore[attr-defined]
    monkeypatch.delenv("TELEGRAM_CHAT_ID", raising=False)  # type: ignore[attr-defined]
    assert main() == 0
    out = capsys.readouterr().out  # type: ignore[attr-defined]
    assert "A. Macro: DATA UNAVAILABLE" in out
    assert "J. Next update" in out
    assert "Historical Win Probability: NOT VALIDATED" in out
    assert out.endswith("sent=False\n")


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


def _assert_hourly_invariants(text: str) -> None:
    for label in _SECTIONS:
        assert label in text
    assert "K." not in text
    assert "strength_score" not in text
    assert "BUY" not in text
    assert "SELL" not in text
    assert "Decision: NO TRADE" in text
    assert text.endswith("Historical Win Probability: NOT VALIDATED")


def test_missing_dxy_tick_macro_is_unavailable() -> None:
    draft = build_draft(paused=False, price_status="LIVE", now=_NOW, dxy=None)
    text = render_hourly(draft)
    assert "A. Macro: DATA UNAVAILABLE" in text
    _assert_hourly_invariants(text)


def test_dxy_decimal_tick_is_printed() -> None:
    tick = Decimal("104.25")
    draft = build_draft(paused=False, price_status="LIVE", now=_NOW, dxy=tick)
    text = render_hourly(draft)
    assert "A. Macro: 104.25" in text
    assert "DATA UNAVAILABLE" not in text.split("A. Macro:", 1)[1].split("\n", 1)[0]
    _assert_hourly_invariants(text)


def test_run_once_fakes_dxy_tick_without_telegram() -> None:
    post = _Posts()
    tick = Decimal("103.50")
    text, sent = run_once(
        _NOW,
        set(),
        paused=False,
        enabled=True,
        price_status="LIVE",
        token=_TOKEN,
        chat_id=7,
        whitelist=frozenset({7}),
        post=post,
        dxy=tick,
    )
    assert sent is True
    assert post.calls == 1
    assert "A. Macro: 103.50" in text
    _assert_hourly_invariants(text)


def test_dxy_bid_without_terminal_is_none(monkeypatch: object) -> None:
    def boom(name: str, package: str | None = None) -> object:
        raise ImportError(name)

    monkeypatch.setattr("importlib.import_module", boom)  # type: ignore[attr-defined]
    assert _dxy_bid(_NOW) is None
