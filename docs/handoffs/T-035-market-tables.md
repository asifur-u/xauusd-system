# T-035 market tables

- Branch `feat/T-035-market` from `c2b1224`. Revision `20261217_0004` revises `20261217_0003`.
- Tables: `market.broker_specs`, `market.prices`, `market.sessions`, `market.market_calendar`, `market.data_gaps`.
- `symbol_id` references `market.symbols (id)` ON DELETE RESTRICT. No new symbols, candles, ticks, or forming candles.
- Text plus CHECK. Clock columns are `time`. Instants are `timestamptz`. `date` is `date`. `weekdays` is `smallint[]`.
- `uv run pytest tests/db/test_market_tables.py -q` — 5 passed. Ruff clean on the new files.
- Downgrade drops only these five tables. No VPS migrate. PR base is `feat/T-034-ops-tables`.
