# T-034 Ops remainder
## Goal
Add migration `20261217_0003` only. Seven ops tables. Column list is this file. Do not look for a section 4 in `docs/`.
## FR/AC ids
DB-0003
## Doc anchors
This file. `docs/database.md` does not hold these columns.
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch
T-032 | feat/T-034-ops-tables
## Files allowed to touch
migrations/versions/20261217_0003_ops_tables.py, tests/db/test_ops_tables.py
## Already exist — do not create again
`ops.config_versions`, `ops.strategy_versions`, `ops.data_status_log`
## Acceptance criteria
- Branch `feat/T-034-ops-tables` from `feat/T-030-core-schema`. `down_revision` is `20261217_0002`. Do not edit `0002`.
- One new migration file. Text plus CHECK. No PostgreSQL ENUM. Times are `timestamptz`. USD amounts are `numeric(12, 2)`, not float.
- No API key, broker password, or equity column. `password_hash` is the only secret column.
- `ops.kill_switch_events` and `ops.audit_log`: REVOKE UPDATE, DELETE.
- Open a new PR. Do not merge. Do not migrate the VPS.

### ops.users
`id uuid` PK, `telegram_chat_id bigint` UNIQUE, `display_name text`, `role text` CHECK `OWNER`, `OPERATOR`, `VIEWER`, `password_hash text`, `timezone text` default `Asia/Dhaka`, `language text`, `quiet_hours jsonb`, `is_active boolean`, `created_at timestamptz`.

### ops.job_runs
`id bigint` identity PK, `cycle_id uuid`, `job_name text`, `stage text`, `scheduled_for timestamptz`, `started_at timestamptz`, `finished_at timestamptz`, `status text` CHECK `OK`, `LATE`, `FAILED`, `SKIPPED`, `error text`, `trace_id text`. Unique `(job_name, scheduled_for)`. Index `(cycle_id)`.

### ops.system_logs
`id bigint` identity PK, `ts timestamptz`, `level text`, `module text`, `cycle_id uuid`, `message text`, `context jsonb`. Index `(ts)`, `(cycle_id)`.

### ops.notification_logs
`id bigint` identity PK, `signal_id uuid` NULL references `signals.signals` ON DELETE RESTRICT, `message_type text`, `dedupe_key text`, `channel text`, `telegram_message_id bigint`, `reply_to_message_id bigint`, `status text` CHECK `QUEUED`, `SENT`, `FAILED`, `attempts integer`, `error text`, `payload_hash text`, `sent_at timestamptz`. Unique `(channel, dedupe_key)` WHERE `status = 'SENT'`. Index `(signal_id)`.

### ops.kill_switch_events
`id bigint` identity PK, `action text` CHECK `PAUSE`, `RESUME`, `SAFE_MODE`, `RISK_LOCK`, `COST_CAP`, `reason text`, `triggered_by text`, `triggered_at timestamptz`, `cleared_at timestamptz`. Index `(triggered_at DESC)`.

### ops.budgets
`id uuid` PK, `provider text`, `period_type text` CHECK `DAY`, `MONTH`, `period_start date`, `cap_usd numeric(12, 2)`, `spent_usd numeric(12, 2)`, `alert_80_sent boolean`. Unique `(provider, period_type, period_start)`.

### ops.audit_log
`id bigint` identity PK, `entity text`, `entity_id text`, `action text`, `old_value jsonb`, `new_value jsonb`, `actor text`, `reason text`, `at timestamptz`. Index `(entity, entity_id)`.
## Out of scope
Collectors, market, signals children, Telegram send, editing `0002`, VPS migrate
## Stop-and-ask triggers
A column above is missing a type you cannot take from this file, or two failed attempts. Do not stop because `docs/` has no section 4.
