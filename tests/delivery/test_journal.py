"""Owner journal only. Signal book stays separate. No send."""

from datetime import UTC, datetime

import pytest

from xauusd.delivery.journal import (
    DATA_UNAVAILABLE,
    SKIPPED,
    TOOK,
    load_marks,
    owner_status,
    record_mark,
)

_NOW = datetime(2026, 12, 19, 12, 0, tzinfo=UTC)
_OK = frozenset({7})


def test_took_and_skipped_append() -> None:
    took = record_mark("/took", signal_id="s1", chat_id=7, whitelist=_OK, now=_NOW)
    skipped = record_mark("/skipped", signal_id="s1", chat_id=7, whitelist=_OK, now=_NOW)
    assert not isinstance(took, str) and not isinstance(skipped, str)
    assert owner_status((took, skipped), "s1") == SKIPPED
    assert took.action == TOOK


def test_stranger_and_blank_store_nothing() -> None:
    assert record_mark("/took", signal_id="s1", chat_id=9, whitelist=_OK, now=_NOW) == (
        DATA_UNAVAILABLE
    )
    assert record_mark("/took", signal_id="  ", chat_id=7, whitelist=_OK, now=_NOW) == (
        DATA_UNAVAILABLE
    )


def test_marks_survive_a_reload(tmp_path) -> None:
    path = tmp_path / "journal.jsonl"
    took = record_mark("/took", signal_id="s1", chat_id=7, whitelist=_OK, now=_NOW, path=path)
    rows = load_marks(path)
    assert rows == (took,)
    assert owner_status(rows, "s1") == TOOK


def test_signal_book_is_not_the_journal() -> None:
    from xauusd.delivery.journal import signal_book

    assert signal_book() == DATA_UNAVAILABLE
    assert owner_status((), "s1") == DATA_UNAVAILABLE


def test_naive_now_raises() -> None:
    with pytest.raises(ValueError):
        record_mark(
            "/took",
            signal_id="s1",
            chat_id=7,
            whitelist=_OK,
            now=_NOW.replace(tzinfo=None),
        )
