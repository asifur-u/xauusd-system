"""Read-only MT5 spec print. Fake terminal. No credentials."""

from types import SimpleNamespace

from xauusd.data.mt5_specs import DATA_UNAVAILABLE, SYMBOLS, format_specs, read_specs


class _Info:
    trade_contract_size = 100
    trade_tick_size = 0.01
    trade_tick_value = 1
    volume_min = 0.01
    volume_step = 0.01


class _Terminal:
    def __init__(self) -> None:
        self.trap = "secret"

    def initialize(self) -> bool:
        return True

    def shutdown(self) -> None:
        return None

    def symbol_select(self, symbol: str, enable: bool) -> bool:
        return symbol in SYMBOLS and enable

    def symbol_info(self, symbol: str) -> object:
        return _Info() if symbol in SYMBOLS else None


def test_specs_are_decimal_and_omit_secrets() -> None:
    text = format_specs(read_specs(_Terminal()))
    assert "XAUUSD" in text and "XAGUSD" in text
    assert "contract_size=100" in text
    assert "secret" not in text
    assert "trap" not in text


def test_failed_init_is_unavailable() -> None:
    dead = SimpleNamespace(
        initialize=lambda: False,
        shutdown=lambda: None,
        symbol_select=lambda *_a, **_k: True,
        symbol_info=lambda *_a, **_k: _Info(),
    )
    rows = read_specs(dead)  # type: ignore[arg-type]
    assert all(row.status == DATA_UNAVAILABLE for row in rows)
