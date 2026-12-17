# T-047 BLS calendar releases
## Goal
Read official BLS figures for the priority indicators. No key or any error stores no number.
## FR/AC ids
Mission sections 4B and 6
## Doc anchors
docs/adr/0007-code-decides.md; migrations/versions/20261217_0002_core_schemas.py economic_events, economic_releases, release_revisions
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch
T-045, T-046 | feat/T-047-bls-releases
## Files allowed to touch
src/xauusd/data/bls_releases.py, tests/data/test_bls_releases.py, .env.example
## Series
Host `https://api.bls.gov/publicAPI/v2/timeseries/data/`. Key name `BLS_API_KEY`.
- CPI: `CUUR0000SA0`
- Core CPI: `CUUR0000SA0L1E`
- Unemployment rate: `LNS14000000`
- Nonfarm payroll: `CES0000000001`
These four are CRITICAL in the mission priority list. Do not add claims, JOLTS, or earnings in this task.
## Tables
`macro.economic_events`: `source`, `event_key`, `name`, `indicator_code`, `country`, `currency`, `impact_level` CHECK CRITICAL, HIGH, MEDIUM, LOW, `scheduled_at`, `period_label`, `source_url`. Unique `(source, event_key)`.
`macro.economic_releases`: `event_id` UNIQUE, `status` CHECK SCHEDULED, RELEASED, REVISED, `unit`, `released_at`, `known_at`, `verification` CHECK VERIFIED, SINGLE_SOURCE, UNVERIFIED, `verified_at`, `official_url`, `surprise`, `surprise_z`.
`macro.release_revisions`: `field` CHECK FORECAST, PREVIOUS, ACTUAL, `value numeric(18, 5)`, `revision_no`, `source`, `known_at`. Append-only. Do not update a revision row.
## Acceptance criteria
- Missing or blank key: no HTTP, status `DATA UNAVAILABLE`, no insert.
- A figure is `Decimal`. A blank or a dot inserts no ACTUAL row.
- `known_at` is timezone-aware UTC or the call raises `ValueError`.
- `impact_level` for these four is CRITICAL. `source` is BLS. Tests use a fake body. No invented forecast. No order. No score.
## Out of scope
A new migration, news text, BEA, claims
## Stop-and-ask triggers
A series id is rejected by the official API, or two failed attempts.
