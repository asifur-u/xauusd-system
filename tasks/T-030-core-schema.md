# T-030 Core schema slice
## Goal
Land migration `20261217_0002` on its own branch. It is already written and uncommitted.
## FR/AC ids
DB-0002
## Doc anchors
docs/database.md, owner database-design paste sections 2 and 11
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch
T-020 | feat/T-030-core-schema
## Files allowed to touch
migrations/versions/20261217_0002_core_schemas.py, tests/db/test_core_schemas.py, docs/database.md
## Acceptance criteria
- Branch from main. Copy only those three files. Leave the price-status edits off this branch.
- Text plus CHECK. No PostgreSQL ENUM type.
- Direction label is `NO TRADE`. Win-prob status default is `NOT VALIDATED`.
- Prices are numeric. Times are timestamptz.
- Append-only tables revoke UPDATE and DELETE.
- `uv run pytest -q -x tests/db/test_core_schemas.py` and ruff on those files are clean.
- Open a PR. Do not merge. Do not apply the migration on the VPS.
## Out of scope
Collectors, COT category math, four-model vote, backtest, pgvector, remaining tables, MT5, Telegram
## Stop-and-ask triggers
Missing input, unclear spec, or two failed attempts.
