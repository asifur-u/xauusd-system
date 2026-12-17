# T-044 Store only a verified FRED yield
## Goal
Read DGS2, DGS10, and DFII10, then insert only a row that fits `macro.yields`.
No key, a dot, or a blank stays `DATA UNAVAILABLE` and is not inserted.
## FR/AC ids
PLAN-FULL 10–23 Jan yields row
## Doc anchors
tasks/PLAN-FULL.md; migrations/versions/20261217_0002_core_schemas.py macro.yields
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch
T-043 | feat/T-044-yield-sync
## Files allowed to touch
src/xauusd/data/fred_yields.py, tests/data/test_fred_yields.py
## Acceptance criteria
- `sync_verified_yields` calls the reader, then `store_yields`. No key does not call HTTP and stores nothing.
- Insert status is only `VERIFIED`. `DATA UNAVAILABLE` is never a `data_status` value.
- `value` must already fit `numeric(8, 4)`. Do not round it into a different number.
- `known_at` must be timezone-aware UTC. Naive or UTC+6 raises `ValueError`.
- Unknown series id is not inserted. Conflict key stays `(series_id, obs_date)`.
## Out of scope
VPS migrate, desk, DXY, calendar, news, a scheduler, order send
## Stop-and-ask triggers
Missing input, unclear spec, or two failed attempts.
