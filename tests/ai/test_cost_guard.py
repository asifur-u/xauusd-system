"""AI daily cap. Unset cap does not invent a limit. No secrets."""

from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

import pytest
import yaml

from xauusd.ai.cost_guard import DATA_UNAVAILABLE, allow_call, daily_cap_usd

_NOW = datetime(2026, 12, 19, 12, 0, tzinfo=UTC)


def test_blank_cap_is_unavailable(tmp_path: Path) -> None:
    path = tmp_path / "config.yaml"
    path.write_text(yaml.safe_dump({"ai": {"daily_cap_usd": ""}}), encoding="utf-8")
    assert daily_cap_usd(path) is None
    assert allow_call(spent_usd=Decimal("0"), cap_usd=None, now=_NOW) == DATA_UNAVAILABLE


def test_under_cap_allows() -> None:
    assert allow_call(spent_usd=Decimal("1.00"), cap_usd=Decimal("10"), now=_NOW) is True


def test_at_cap_blocks() -> None:
    assert allow_call(spent_usd=Decimal("10"), cap_usd=Decimal("10"), now=_NOW) is False


def test_proposed_call_counts_against_cap() -> None:
    assert (
        allow_call(
            spent_usd=Decimal("9.5"),
            cap_usd=Decimal("10"),
            now=_NOW,
            proposed_usd=Decimal("1"),
        )
        is False
    )


def test_repo_cap_unset() -> None:
    assert daily_cap_usd(Path("config/config.yaml")) is None


def test_naive_now_raises() -> None:
    with pytest.raises(ValueError):
        allow_call(
            spent_usd=Decimal("0"),
            cap_usd=Decimal("1"),
            now=_NOW.replace(tzinfo=None),
        )
