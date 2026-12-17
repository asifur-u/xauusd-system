# T-049 CFTC gold COT

Branch `feat/T-049-cftc-cot` from `20b0ba0`. No migration.

`collect_gold_cot` reads only `https://www.cftc.gov/dea/newcot/f_disagg.txt`.
One market whose name is `GOLD` becomes `report_type` DISAGGREGATED.
Zero or two GOLD names, HTTP 404, or a parse error returns DATA UNAVAILABLE and inserts nothing.
`trader_category` is the column group on that file. Contracts are Decimal. A blank cell stays null.
`weekly_change_net`, `percentile_3y`, and `percentile_5y` stay null. No `known_at`.
`fetched_at` must be timezone-aware UTC or the call raises ValueError.
Tests use a fixture excerpt. `pytest -q tests/data/test_cftc_cot.py`: 4 passed. ruff and mypy clean.
