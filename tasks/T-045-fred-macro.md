# T-045 FRED TIPS, breakeven, and fed funds
## Goal
Read three official FRED series. A missing key, a dot, or an error stores nothing.
## FR/AC ids
Mission section 4F
## Doc anchors
docs/adr/0007-code-decides.md; migrations/versions/20261217_0002_core_schemas.py macro.yields
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch
none | feat/T-045-fred-macro
## Files allowed to touch
src/xauusd/data/fred_macro.py, tests/data/test_fred_macro.py, migrations/versions/20261217_0010_fred_macro_catalog.py, .env.example
## Series
- TIPS 10-year yield is already `DFII10`. Do not add a second id and do not refetch it here.
- Breakeven: `T10YIE` (10-Year Breakeven Inflation Rate).
- Effective fed funds, daily: `DFF` (Federal Funds Effective Rate).
## Table
`macro.series_catalog`: `series_id`, `name`, `unit`, `frequency`, `source`, `is_critical`.
`macro.yields`: `series_id`, `obs_date`, `value numeric(8, 4)`, `source`, `data_status`, `known_at`. Status CHECK is only LIVE, DELAYED, STALE, MISSING, VERIFIED.
Migration `20261217_0010` revises `20261217_0009`. Insert the two new catalog rows. `ON CONFLICT (series_id) DO NOTHING`. Downgrade deletes those two series from `macro.yields`, then the catalog rows. Do not delete `DFII10`.
## Acceptance criteria
- No `FRED_API_KEY`, a blank key, or a fetch error: no HTTP result is stored, value is null, status is `DATA UNAVAILABLE`. That status is not inserted.
- A real observation is `Decimal` and `VERIFIED`. A value that does not already fit `numeric(8, 4)` is not stored and is not rounded.
- `known_at` must be timezone-aware UTC. Naive or any other offset raises `ValueError`.
- Tests use a fake fetch. No live key. No order call. No score and no BUY or SELL.
## Out of scope
DXY, yield-curve spread, VPS migrate, editing `fred_yields.py`
## Stop-and-ask triggers
The official FRED title for an id above does not match, or two failed attempts.
