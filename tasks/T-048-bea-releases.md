# T-048 BEA calendar releases
## Goal
Read official BEA figures for GDP, PCE, and Core PCE. No key stores no number.
## FR/AC ids
Mission sections 4C and 6
## Doc anchors
docs/adr/0007-code-decides.md; tasks/T-047-bls-releases.md tables
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch
T-047 | feat/T-048-bea-releases
## Files allowed to touch
src/xauusd/data/bea_releases.py, tests/data/test_bea_releases.py, .env.example
## Source
Host `https://apps.bea.gov/api/data`. Dataset NIPA. Key name `BEA_API_KEY`.
Indicators in this task, impact CRITICAL: GDP, PCE, Core PCE.
Do not hardcode a NIPA table id. Ask the official API for the table list and use the one table whose official description matches that indicator. Two matches, or none: stop, store nothing.
Personal income, consumption, the GDP price index, and real GDP wait. Their impact is not in the priority list.
## Tables
Same three tables as T-047. `source` is BEA. Revisions are append-only. No new migration.
## Acceptance criteria
- Missing or blank key, or an API error: no stored number, status `DATA UNAVAILABLE`.
- Values are `Decimal`. `known_at` is timezone-aware UTC or the call raises.
- Do not compute a surprise when forecast or actual is missing.
- Tests use a fake body. No order. No score. No BUY or SELL.
## Out of scope
BLS series, news licence, a guessed table id
## Stop-and-ask triggers
The table list is ambiguous, or two failed attempts.
