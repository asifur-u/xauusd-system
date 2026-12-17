# T-045 handoff

- Branch: `feat/T-045-fred-macro` from `feat/T-044-yield-sync` (0009 is the parent revision).
- Added `T10YIE` and `DFF` only. `DFII10` is not inserted, fetched, or deleted.
- Migration `20261217_0010` revises `20261217_0009`. Downgrade deletes those two series from `macro.yields`, then the catalog rows.
- No key, a blank key, or a fetch error: nothing stored. Value null. Status `DATA UNAVAILABLE` (not inserted).
- A fitting observation is `Decimal` and `VERIFIED`. Values outside `numeric(8, 4)` are not stored and not rounded.
- `known_at` must be timezone-aware UTC. Naive or any other offset raises `ValueError`.
- HTTP uses 3 attempts and a 20s timeout. Tests use a fake fetch. No live key. No order call.
- `.env.example` already has empty `FRED_API_KEY`. `fred_yields.py` was not edited.
