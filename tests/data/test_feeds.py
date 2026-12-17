"""Missing-feed gate: eight names stay DATA UNAVAILABLE."""

from decimal import Decimal
from pathlib import Path

import pytest

import xauusd.data.feeds as feeds
from xauusd.data.feeds import DATA_UNAVAILABLE, FEED_NAMES, feed_status

SOURCE = Path(feeds.__file__)
_OTHER_FEEDS = tuple(name for name in FEED_NAMES if name != "dxy")


class _Fake:
    def __init__(self, tick: Decimal | None) -> None:
        self.tick = tick


@pytest.mark.parametrize("name", FEED_NAMES)
def test_named_feed_is_unavailable(name: str) -> None:
    assert feed_status(name) == DATA_UNAVAILABLE
    assert DATA_UNAVAILABLE == "DATA UNAVAILABLE"


def test_eight_names() -> None:
    assert FEED_NAMES == (
        "macro",
        "calendar",
        "news",
        "yields",
        "dxy",
        "cot",
        "futures",
        "sentiment",
    )


def test_unknown_feed_raises() -> None:
    with pytest.raises(ValueError):
        feed_status("price")


def test_dxy_decimal_tick_is_not_unavailable() -> None:
    fake = _Fake(Decimal("104.25"))
    assert isinstance(fake.tick, Decimal)
    assert feed_status("dxy", tick=fake.tick) != DATA_UNAVAILABLE


def test_dxy_missing_tick_is_unavailable() -> None:
    fake = _Fake(None)
    assert feed_status("dxy", tick=fake.tick) == DATA_UNAVAILABLE


@pytest.mark.parametrize("name", _OTHER_FEEDS)
def test_other_feeds_stay_unavailable(name: str) -> None:
    fake = _Fake(Decimal("104.25"))
    assert feed_status(name, tick=fake.tick) == DATA_UNAVAILABLE


def test_source_has_no_http_or_order() -> None:
    text = SOURCE.read_text(encoding="utf-8").lower()
    for banned in ("httpx", "urllib", "requests", "order_send", "buy", "sell", "strength_score"):
        assert banned not in text
