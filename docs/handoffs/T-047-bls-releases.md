# T-047 handoff
- Branch feat/T-047-bls-releases. Rebased onto origin/main 703b46e. Tip cb54db8. Rebase conflict was only .env.example; kept BLS_API_KEY and BEA_API_KEY. Not pushed.
- src/xauusd/data/bls_releases.py reads CUUR0000SA0, CUUR0000SA0L1E, LNS14000000, CES0000000001 from https://api.bls.gov/publicAPI/v2/timeseries/data/.
- Missing or blank BLS_API_KEY: no HTTP, status DATA UNAVAILABLE, no insert.
- Figures are Decimal. A blank or a dot inserts no ACTUAL row. No forecast is stored.
- known_at must be timezone-aware UTC or ValueError. impact_level CRITICAL. source BLS.
- uv run pytest -q tests/data/test_bls_releases.py — 8 passed. Fake body only. No new migration. No order.
- Do not mark done until green CI. Do not add claims, JOLTS, or earnings.
