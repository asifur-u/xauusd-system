"""Price freshness windows for XAUUSD."""

from datetime import timedelta

import pytest

from xauusd.data.freshness import DELAYED, LIVE, STALE, VERIFIED, allows_green, xauusd_price_status


def test_live_at_five_minutes() -> None:
    assert xauusd_price_status(timedelta(minutes=5)) == LIVE
    assert allows_green(LIVE) is True


def test_delayed_between_five_and_fifteen() -> None:
    assert xauusd_price_status(timedelta(minutes=5, seconds=1)) == DELAYED
    assert xauusd_price_status(timedelta(minutes=15)) == DELAYED
    assert allows_green(DELAYED) is False


def test_stale_after_fifteen_minutes() -> None:
    assert xauusd_price_status(timedelta(minutes=15, seconds=1)) == STALE
    assert allows_green(STALE) is False


def test_verified_allows_green() -> None:
    assert allows_green(VERIFIED) is True


def test_negative_age_raises() -> None:
    with pytest.raises(ValueError):
        xauusd_price_status(timedelta(seconds=-1))
