"""Missing-feed gate: eight names stay DATA UNAVAILABLE."""

import pytest

from xauusd.data.feeds import DATA_UNAVAILABLE, FEED_NAMES, feed_status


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
