# Handoff — T-001
Done: `src/xauusd/risk/lot.py::lot_size` matches the formula locked in `tests/risk/test_lot_size.py`. Decimal only, floor toward zero to `lot_step`, 0 below `min_lot`, `ValueError` when SL==entry, `TypeError` on non-Decimal. Tests reformatted so `ruff format --check` is clean.
Not done: reviewer + human approval (high-risk tier).
Decisions: no extra guards beyond the tests (tick_size/lot_step assumed positive).
Risks: requirements.md still has no lot formula; the tests remain the spec.
Next agent should: independent review. Do not change the formula.
Verification (`.venv` Python 3.12; `uv` not on PATH):
- pytest tests/risk/test_lot_size.py: 7 passed
- ruff check src/xauusd/risk tests/risk: All checks passed
- ruff format --check: 3 files already formatted
- mypy src: Success, no issues in 10 source files
- policy_check: OK
