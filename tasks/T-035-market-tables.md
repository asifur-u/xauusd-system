# T-035 Market remainder
## Goal
Add migration `20261217_0004` only. Five market tables. Column list is this file. Do not look for a section 5 in `docs/`.
## FR/AC ids
DB-0004
## Doc anchors
This file. `docs/database.md` does not hold these columns.
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch
T-034 | feat/T-035-market
## Files allowed to touch
migrations/versions/20261217_0004_market_tables.py, tests/db/test_market_tables.py
## Already exist — do not create again
`market.symbols`, `market.candles`
## Acceptance criteria
- Branch `feat/T-035-market` from `feat/T-034-ops-tables`. `down_revision` is `20261217_0003`. Do not edit `0002` or `0003`.
- One new migration file. Text plus CHECK. No PostgreSQL ENUM. Instants are `timestamptz`. Prices match candles: `numeric(18, 5)`.
- `symbol_id bigint` references `market.symbols` ON DELETE RESTRICT.
- No tick table. No forming-candle table. Open a new PR. Do not merge. Do not migrate the VPS.

### market.broker_specs
`id bigint` identity PK, `symbol_id`, `contract_size numeric(18, 2)`, `tick_size numeric(18, 5)`, `tick_value numeric(12, 2)`, `account_currency text`, `volume_min numeric(10, 2)`, `volume_max numeric(10, 2)`, `volume_step numeric(10, 2)`, `digits smallint`, `commission_per_lot numeric(12, 2)`, `server_utc_offset_minutes integer`, `valid_from timestamptz`, `valid_to timestamptz`, `spec_hash text`. Unique `(symbol_id, valid_from)`.

### market.prices
`id bigint` identity PK, `symbol_id`, `time timestamptz`, `bid numeric(18, 5)`, `ask numeric(18, 5)`, `spread numeric(18, 5)`, `source text`, `data_status text` CHECK `LIVE`, `DELAYED`, `STALE`, `MISSING`, `VERIFIED`, `fetched_at timestamptz`. Unique `(symbol_id, source, time)`. Index `(symbol_id, time DESC)`.

### market.sessions
`id bigint` identity PK, `name text` CHECK `ASIA`, `LONDON`, `NEW_YORK`, `OVERLAP`, `tz text`, `local_start time`, `local_end time`, `weekdays smallint[]`, `valid_from timestamptz`, `valid_to timestamptz`. `local_start` and `local_end` are clock times, not timestamptz.

### market.market_calendar
`id bigint` identity PK, `market text`, `date date`, `status text` CHECK `OPEN`, `CLOSED`, `EARLY_CLOSE`, `open_time time`, `close_time time`, `note text`. Unique `(market, date)`. `open_time` and `close_time` are clock times.

### market.data_gaps
`id bigint` identity PK, `symbol_id`, `timeframe text`, `gap_start timestamptz`, `gap_end timestamptz`, `detected_at timestamptz`, `filled_at timestamptz`. Index `(symbol_id, timeframe, filled_at)`.
## Out of scope
Collectors, MT5 reads, editing earlier migrations, VPS migrate
## Stop-and-ask triggers
A column above is missing a type you cannot take from this file, or two failed attempts. Do not stop because `docs/` has no section 5.
