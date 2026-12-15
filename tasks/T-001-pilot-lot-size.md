# T-001 Pilot: lot-size calculator (FR: risk / lot formula in docs/requirements.md)
Agent: risk-dev (tests first by test-dev)  | Tier: HIGH
Goal: `src/xauusd/risk/lot.py::lot_size(equity, risk_pct, entry, sl, tick_value, tick_size, lot_step, min_lot) -> Decimal`
Rules: Decimal only, round DOWN to lot_step, return 0 if below min_lot, raise on SL==entry.
Acceptance: property tests (never exceeds risk_pct), edge cases, ruff/mypy/policy_check green.
