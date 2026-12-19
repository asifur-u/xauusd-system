# T-107 — Schema chain and isolated restore rehearsal
## Goal
Prove the Alembic chain through 0012 and a fail-closed isolated restore drill. Do not migrate VPS or live `xauusd`.
## FR/AC ids
DB-0002; T-104 package DB; T-030; AC-22 restore.
## Doc anchors
[T-104 DB](T-104-multi-asset-plan.md#work-packages-and-dependencies) · [T-030](T-030-core-schema.md) · [database](../docs/database.md)
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch | Worktree
103 in review (owner authorized next) | `feat/T-107-db-rehearsal` | `C:/projects/wt-T-107-run`
## Files allowed to touch
`src/xauusd/db/rehearsal.py`, `tests/db/test_rehearsal.py`, `docs/handoffs/T-107-db-rehearsal.md`
Do not edit `.env`, `docker-compose.yml`, or `migrations/versions/`. Do not run `alembic upgrade` or `pg_dump` against a live host.
## Acceptance criteria
- Single linear chain 0001→0012. Head `20261219_0012`. 0009–0012 exist in order. No PostgreSQL ENUM in those files.
- Isolated restore target must not be database name `xauusd`. Missing URL, live name, or failed dump/restore → DATA UNAVAILABLE / refused, original files unchanged.
- Tests fake dump/restore. No real Postgres required. Never write secrets. Stage 1 no orders.
- Record current repo head and that VPS apply is still owner-gated. T-030 stays unmerged on VPS.
## Out of scope
Live pg_dump, VPS alembic, SNAP schema, FEED, merge/push/deploy.
## Stop-and-ask
Unknown deployed revision on VPS, or a request to migrate production. Two failures: stop.
