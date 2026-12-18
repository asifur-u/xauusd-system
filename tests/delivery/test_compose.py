"""The hourly compose calls every section. An empty book does not invent a trade."""

from datetime import UTC, datetime

import pytest

from xauusd.delivery.compose import DATA_UNAVAILABLE, NO_TRADE, SECTIONS, compose_sections

_NOW = datetime(2026, 12, 19, 12, 0, tzinfo=UTC)


def test_every_section_is_present() -> None:
    rows = compose_sections(_NOW)
    assert tuple(rows) == SECTIONS
    assert rows["decision"] == NO_TRADE
    assert rows["chosen"] == DATA_UNAVAILABLE
    assert rows["smoke"] == "SMOKE TEST"
    assert rows["levels"] == DATA_UNAVAILABLE


def test_naive_now_raises() -> None:
    with pytest.raises(ValueError):
        compose_sections(_NOW.replace(tzinfo=None))
