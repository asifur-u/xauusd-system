"""Phase-1 asset rows. Blank ticks are DATA UNAVAILABLE. No guessed numbers."""

from decimal import Decimal
from pathlib import Path

from xauusd.risk.asset_config import DATA_UNAVAILABLE, PHASE1, load_asset
from xauusd.risk.lot import risk_caps


def test_repo_config_has_four_phase1_rows_and_no_guessed_ticks() -> None:
    for symbol in PHASE1:
        spec = load_asset(symbol)
        assert spec.status == DATA_UNAVAILABLE
        assert spec.tick_value is None
        assert spec.contract_size is None
        assert spec.quantity is None
    per_trade, daily = risk_caps()
    assert per_trade == Decimal("0.005")
    assert daily == Decimal("0.01")


def test_filled_row_is_decimal(tmp_path: Path) -> None:
    path = tmp_path / "config.yaml"
    path.write_text(
        "assets:\n"
        "  XAUUSD:\n"
        '    contract_size: "100"\n'
        '    tick_value: "1"\n'
        '    tick_size: "0.01"\n'
        '    lot_step: "0.01"\n'
        '    min_lot: "0.01"\n'
        '    quantity: "1"\n',
        encoding="utf-8",
    )
    spec = load_asset("XAUUSD", path)
    assert spec.status == "OK"
    assert spec.tick_value == Decimal("1")
    assert spec.contract_size == Decimal("100")


def test_unknown_symbol_is_unavailable() -> None:
    assert load_asset("SOLUSDT").status == DATA_UNAVAILABLE
