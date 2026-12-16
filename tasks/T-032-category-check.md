# T-032 Signal category check
## Goal
`signals.category` allows only the six score labels.
## FR/AC ids
DB-0002
## Doc anchors
docs/database.md, owner paste enum table `signal_category`
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch
T-030 | feat/T-030-core-schema
## Files allowed to touch
migrations/versions/20261217_0002_core_schemas.py, tests/db/test_core_schemas.py
## Acceptance criteria
- Category values are only NORMAL, GOOD, GREAT, STRONG, SUPER STRONG, PERFECT.
- `NO TRADE` stays a direction. `BLOCKED` stays a state. Neither is a category.
- NULL stays allowed. Do not add a PostgreSQL ENUM type.
- The test fails if those two extra labels are in the category check.
- Push to the open PR https://github.com/asifur-u/xauusd-system/pull/24. Do not open a new PR. Do not merge. Do not apply the migration on the VPS.
## Out of scope
New tables, collectors, four-model vote, backtest, MT5, Telegram
## Stop-and-ask triggers
Missing input, unclear spec, or two failed attempts.
