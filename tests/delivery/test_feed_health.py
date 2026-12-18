"""Eight feeds. Missing status stays DATA UNAVAILABLE. No HTTP."""

from xauusd.data.feeds import FEED_NAMES
from xauusd.delivery.feed_health import DATA_UNAVAILABLE, feed_health


def test_missing_map_is_unavailable() -> None:
    board = feed_health(None)
    assert board.status == DATA_UNAVAILABLE
    assert board.live_count == 0
    assert tuple(name for name, _ in board.rows) == FEED_NAMES


def test_one_live_feed_counts() -> None:
    board = feed_health({"dxy": "LIVE"})
    assert board.live_count == 1
    assert board.status == "OK"
    assert dict(board.rows)["news"] == DATA_UNAVAILABLE
