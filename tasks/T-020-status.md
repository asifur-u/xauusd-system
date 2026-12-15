# T-020 Data-status table
## Goal
Append-only `ops.data_status_log` for feed status changes.
## FR/AC ids
FR-M27-02
## Doc anchors
database design section 4, ops.data_status_log
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch
ADR-0004 | feat/T-020-status
## Files allowed to touch
migrations/, src/xauusd/db/, tests/db/
## Acceptance criteria
- Columns: id, feed_name, status, previous_status, last_data_time, age_seconds, detail, observed_at timestamptz.
- Status values: LIVE, DELAYED, STALE, MISSING, VERIFIED.
- Status is text with a CHECK constraint, not a PostgreSQL ENUM type.
- Migration is reversible. The app role cannot UPDATE or DELETE this table.
## Out of scope
Collectors, scoring, Telegram
## Stop-and-ask triggers
Missing input, unclear spec, or two failed attempts.
