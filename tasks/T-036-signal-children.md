# T-036 Signal children
## Goal
Add migration `20261217_0005` only. Six signal child tables. Column list is this file. Do not look for a section 9 in `docs/`.
## FR/AC ids
DB-0005
## Doc anchors
This file. `src/xauusd/signals/checks.py` uses `DATA UNAVAILABLE` with a space.
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch
T-035 | feat/T-036-signal-children
## Files allowed to touch
migrations/versions/20261217_0005_signal_children.py, tests/db/test_signal_children.py
## Already exist — do not create again
`signals.signals`, `signals.signal_events`, `signals.outcomes`
## Acceptance criteria
- Branch `feat/T-036-signal-children` from `feat/T-035-market`. `down_revision` is `20261217_0004`. Do not edit earlier migrations.
- One new migration file. Text plus CHECK. No PostgreSQL ENUM. Times are `timestamptz`.
- Every `signal_id` references `signals.signals` ON DELETE RESTRICT.
- No equity column. No lot float. REVOKE UPDATE, DELETE on all six tables.
- Open a new PR. Do not merge. Do not migrate the VPS.

### signals.score_components
PK `(signal_id, module, name)`. `module text` CHECK `M1` through `M29`. `name text`. `raw_value numeric(10, 4)`, `weight numeric(10, 4)`, `weighted_points numeric(10, 4)`. `cap_applied boolean`. `data_status text` CHECK `LIVE`, `DELAYED`, `STALE`, `MISSING`, `VERIFIED`.

### signals.green_checks
PK `(signal_id, check_no)`. `check_no smallint` CHECK 1 through 11. `status text` CHECK `PASS`, `FAIL`, `PENDING`, `DATA UNAVAILABLE`. `detail text`. `data_ref jsonb`.

### signals.evidence
`id bigint` identity PK. `signal_id`. `side text` CHECK `SUPPORT`, `OPPOSE`. `module text`. `text text` (column name is `text`). `data_ref jsonb`. Index `(signal_id, side)`.

### signals.invalidations
`id bigint` identity PK. `signal_id`. `condition_text text`. `condition_expr jsonb`. `triggered_at timestamptz`. Index `(signal_id)`.

### signals.risk_plans
PK `signal_id`. `risk_pct numeric(7, 4)`. `sl_distance numeric(18, 5)`. `lot_formula_version text`. `lot_per_1000_usd numeric(10, 4)`. `daily_risk_used_pct numeric(7, 4)`. `streak_level integer`. `blocked boolean`. `block_reason text`.

### signals.alerts
`id bigint` identity PK. `signal_id`. `channel text` CHECK `TELEGRAM`, `DASHBOARD`. `kind text`. `sent_at timestamptz`. `delivery_status text` with no CHECK. `message_hash text`. `dedupe_key text` UNIQUE.
## Out of scope
Score math, state machine, Telegram send, editing earlier migrations, VPS migrate
## Stop-and-ask triggers
A column above is missing a type you cannot take from this file, or two failed attempts. Do not stop because `docs/` has no section 9.
