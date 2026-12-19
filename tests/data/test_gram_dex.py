"""GRAM collector. Unpinned contract does not fetch. Fake HTTP only."""

from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

import pytest
import yaml

from xauusd.data.gram_dex import DATA_UNAVAILABLE, collect_gram, pinned_contract

_NOW = datetime(2026, 12, 19, 12, 0, tzinfo=UTC)
_PIN = "pinned-in-test"


def _tick() -> dict[str, object]:
    return {"known_at": _NOW, "price": "1.25"}


def test_unpinned_contract_does_not_call() -> None:
    def transport(contract: str) -> dict[str, object]:
        raise AssertionError(contract)

    for contract in (None, "", "CONFIGURE_ME"):
        assert collect_gram(contract=contract, transport=transport, now=_NOW) == DATA_UNAVAILABLE


def test_config_blank_is_unpinned(tmp_path: Path) -> None:
    path = tmp_path / "config.yaml"
    path.write_text(yaml.safe_dump({"gram": {"contract": ""}}), encoding="utf-8")
    assert pinned_contract(path) is None
    assert pinned_contract(Path("config/config.yaml")) is None


def test_fake_http_returns_decimal() -> None:
    def transport(contract: str) -> dict[str, object]:
        assert contract == _PIN
        return _tick()

    row = collect_gram(contract=_PIN, transport=transport, now=_NOW)
    assert not isinstance(row, str)
    assert row.price == Decimal("1.25")
    assert row.contract == _PIN


def test_missing_tick_is_data_unavailable() -> None:
    def transport(contract: str) -> dict[str, object] | None:
        return None

    assert collect_gram(contract=_PIN, transport=transport, now=_NOW) == DATA_UNAVAILABLE


def test_naive_now_raises() -> None:
    with pytest.raises(ValueError):
        collect_gram(contract=_PIN, transport=lambda c: _tick(), now=_NOW.replace(tzinfo=None))
