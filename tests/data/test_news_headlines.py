"""News headlines. No fetch without a confirmed licence. Hash and dedupe only."""

from datetime import UTC, datetime

import pytest

from xauusd.data.news_headlines import DATA_UNAVAILABLE, load_headlines

_NOW = datetime(2026, 12, 19, 12, 0, tzinfo=UTC)
_LICENCE = "confirmed-in-test"


def _item(url: str = "https://example.test/a") -> dict[str, object]:
    return {
        "headline": "CPI print",
        "publisher": "injected",
        "source": "injected",
        "published_at": _NOW,
        "url": url,
        "known_at": _NOW,
    }


def test_unconfirmed_licence_does_not_call() -> None:
    def transport() -> list[dict[str, object]]:
        raise AssertionError("fetch")

    for licence in (None, "", "CONFIGURE_ME"):
        assert (
            load_headlines(_NOW, licence=licence, transport=transport) == DATA_UNAVAILABLE
        )


def test_hash_and_dedupe_injected_rows() -> None:
    first = _item()
    dup = _item()
    other = _item("https://example.test/b")
    rows = load_headlines(_NOW, (first, dup, other), licence=_LICENCE)
    assert not isinstance(rows, str)
    assert len(rows) == 2
    assert rows[0].url_hash != rows[1].url_hash
    assert not hasattr(rows[0], "body")


def test_body_is_rejected() -> None:
    item = _item()
    item["body"] = "full text"
    assert load_headlines(_NOW, (item,), licence=_LICENCE) == DATA_UNAVAILABLE


def test_missing_rows_are_data_unavailable() -> None:
    assert load_headlines(_NOW, None, licence=_LICENCE) == DATA_UNAVAILABLE


def test_naive_now_raises() -> None:
    with pytest.raises(ValueError):
        load_headlines(_NOW.replace(tzinfo=None), (), licence=_LICENCE)
