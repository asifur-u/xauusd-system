# T-049 CFTC gold COT
## Goal
Store the latest official disaggregated gold futures COT row. A bad file stores no position.
## FR/AC ids
Mission section 4E
## Doc anchors
docs/adr/0007-code-decides.md; migrations/versions/20261217_0002_core_schemas.py cot_reports, cot_positions
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch
T-048 | feat/T-049-cftc-cot
## Files allowed to touch
src/xauusd/data/cftc_cot.py, tests/data/test_cftc_cot.py
## Source
Index `https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm`.
Current file `https://www.cftc.gov/dea/newcot/f_disagg.txt` only. A 404 or a parse error returns `DATA UNAVAILABLE`. Do not use another host.
This slice is `report_type` DISAGGREGATED. Do not write a LEGACY row.
## Tables
`macro.cot_reports`: `market_code`, `report_type`, `as_of_date`, `release_date`, `open_interest numeric(18, 2)`, `source_url`, `fetched_at`. Unique `(market_code, report_type, as_of_date)`.
`macro.cot_positions`: `trader_category`, `long_contracts`, `short_contracts`, `spread_contracts`, `net_contracts`, `weekly_change_net`, `percentile_3y`, `percentile_5y`. Primary key `(report_id, trader_category)`.
There is no `known_at` column. Do not add one. `fetched_at` is the UTC time of the fetch.
## Acceptance criteria
- Keep the row whose official market name is GOLD. More than one GOLD market: stop and store nothing.
- `trader_category` is the official group name on that file. Contracts are `Decimal`. A blank cell stays null. Do not fill a zero.
- `weekly_change_net` stays null unless that change is a column on the file. Percentile columns stay null.
- Tests use a fixture excerpt. No order. No score. This is not live order flow.
## Out of scope
Legacy commercial report, a 3-year percentile, a new migration
## Stop-and-ask triggers
The file has no market named GOLD, or two failed attempts.
