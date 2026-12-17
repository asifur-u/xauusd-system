# Handoff — T-059 DXY on the hourly report
Done: Section A Macro prints a faked Decimal DXY tick, or `DATA UNAVAILABLE` when the tick is missing. `build_draft`/`run_once` take `dxy: Decimal | None`. Decision stays NO TRADE. Win probability stays NOT VALIDATED. No section K, no `strength_score`, no BUY/SELL. Tests fake the tick. No live Telegram. No order.
Not done: live MT5 DXY in `main()`/`beat` (default still missing). Do not merge.
Decisions: Macro value is the Decimal (`format(..., "f")`) or None. No new report letter.
Risks: Beat still omits `dxy`, so production hourly Macro stays unavailable until a later wiring task.
Next agent should: reviewer on `feat/T-059-dxy-report`, different model. Do not merge.
pytest: `tests/delivery/test_hourly_local.py` 9 passed.
