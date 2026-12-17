# Handoff — T-058 DXY from MT5
Done: `collect_dxy` reads `market.dxy_symbol` (`DXY`) from a faked investor terminal (`symbol_select` then `symbol_info_tick`). A live tick is `Decimal` on `market.prices` with timezone-aware UTC `known_at`. Missing symbol, blank tick, stale quote, or error stores nothing and returns `DATA UNAVAILABLE`. No `MetaTrader5` import, no order, no `strength_score`. `pytest tests/data/test_dxy.py`: 9 passed. ruff and mypy clean.
Not done: live terminal read. Do not migrate the VPS. `feeds.feed_status("dxy")` stays the gate (`DATA UNAVAILABLE`) even after a stored tick.
Decisions: prices go through `market.prices` (symbol lookup by `DXY`), not `macro.dollar_data`. Stale (>15 min) is unavailable, not `STALE`. Caller supplies the opened investor terminal.
Risks: broker must list `DXY`. Hung `symbol_info_tick` thread is not killed on timeout.
Next agent should: reviewer on `feat/T-058-dxy-mt5`, different model than the author. Do not merge.
