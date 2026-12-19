"""BTC/ETH candles. Unnamed exchange does not fetch. Fake HTTP only."""

from datetime import UTC, datetime
from decimal import Decimal

import pytest

from xauusd.data.crypto_candles import DATA_UNAVAILABLE, collect_crypto

_NOW = datetime(2026, 12, 19, 12, 0, tzinfo=UTC)


def _bar() -> dict[str, object]:
    return {
        "known_at": _NOW,
        "open": "90000",
        "high": "91000",
        "low": "89000",
        "close": "90500",
    }


def test_unset_exchange_does_not_call() -> None:
    def transport(symbol: str) -> list[dict[str, object]]:
        raise AssertionError(symbol)

    for exchange in (None, "", "CONFIGURE_ME"):
        assert (
            collect_crypto("BTCUSDT", exchange=exchange, transport=transport, now=_NOW)
            == DATA_UNAVAILABLE
        )


def test_fake_http_returns_decimals() -> None:
    def transport(symbol: str) -> list[dict[str, object]]:
        assert symbol == "ETHUSDT"
        return [_bar()]

    rows = collect_crypto("ETHUSDT", exchange="named-in-test", transport=transport, now=_NOW)
    assert not isinstance(rows, str)
    assert rows[0].close == Decimal("90500")
    assert rows[0].symbol == "ETHUSDT"


def test_missing_bar_is_data_unavailable() -> None:
    def transport(symbol: str) -> list[dict[str, object]]:
        return []

    assert (
        collect_crypto("BTCUSDT", exchange="named-in-test", transport=transport, now=_NOW)
        == DATA_UNAVAILABLE
    )


def test_phase2_symbol_is_unavailable() -> None:
    def transport(symbol: str) -> list[dict[str, object]]:
        raise AssertionError(symbol)

    assert collect_crypto("SOLUSDT", exchange="named-in-test", transport=transport, now=_NOW) == (
        DATA_UNAVAILABLE
    )


def test_naive_now_raises() -> None:
    with pytest.raises(ValueError):
        collect_crypto(
            "BTCUSDT",
            exchange="named-in-test",
            transport=lambda s: [_bar()],
            now=_NOW.replace(tzinfo=None),
        )
