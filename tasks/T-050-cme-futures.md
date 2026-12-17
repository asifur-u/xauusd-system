# T-050 CME gold futures
## Status
SKIPPED
## Goal
Do not fetch. No licensed CME source. The report shows DATA UNAVAILABLE.
## FR/AC ids
Mission section 4D
## Doc anchors
docs/adr/0007-code-decides.md; migrations/versions/20261217_0007_news_macro.py macro.gold_futures
## Owner | Model tier | Risk tier
data-dev | T2 | High
## Depends on | Branch
terms written below | none
## Files allowed to touch
none until the owner fills the terms line
## Table
`macro.gold_futures`: `contract`, `expiry_date`, `snapshot_time`, `price numeric(18, 5)`, `volume numeric(18, 2)`, `open_interest numeric(18, 2)`, `"precision"` CHECK EXACT or APPROXIMATE, `source`, `data_status` CHECK LIVE, DELAYED, STALE, MISSING, VERIFIED.
## Acceptance criteria
- Status is SKIPPED. No HTTP. No sample price. No licensed CME source. The report shows `DATA UNAVAILABLE`, not a row.
- Owner terms, 17 Dec 2026: no licensed CME source. Do not start a collector.
## Out of scope
Volume profile, a public webpage scrape, order send
## Stop-and-ask triggers
Start is the trigger. Stop until the terms line is filled.
