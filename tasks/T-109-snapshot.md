# T-109 — Append-only market snapshot
## Goal
Freeze one instrument at one as_of UTC. Same id always reads the same payload. No UPDATE/DELETE.
## FR/AC ids
AC-01; T-104 package SNAP; analysis.snapshots in 0002.
## Doc anchors
[T-104 SNAP](T-104-multi-asset-plan.md#work-packages-and-dependencies) · [0002 snapshots](../migrations/versions/20261217_0002_core_schemas.py)
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch | Worktree
FEED T-108 in review (owner authorized next) | `feat/T-109-snapshot` | `C:/projects/wt-T-109-run`
## Files allowed to touch
`src/xauusd/db/snapshot.py`, `tests/db/test_snapshot.py`, `docs/handoffs/T-109-snapshot.md`
Do not edit migrations, `.env`, or FEED collectors. No live Postgres required.
## Acceptance criteria
- Keys: instrument, as_of UTC, source_at, known_at, payload_hash, schema/config/strategy/prompt versions, optional model_run, data_quality reasons.
- Append-only in-memory store: freeze once; second write of the same id is refused. No update/delete API.
- Same snapshot id reconstructs the same payload and hash. A later freeze cannot change an earlier row.
- Missing or stale critical feed → DATA UNAVAILABLE / NO TRADE quality. Do not invent prices or rewrite timestamps.
- Desk projection omits secrets, equity, and credentials. Naive as_of raises. Stage 1 no orders.
## Out of scope
Alembic, VPS, HOME login, live MT5, merge/push/deploy.
## Stop-and-ask
Need for a new migration, or >400-line PR. Two failures: stop.
