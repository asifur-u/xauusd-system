# T-048 handoff
- Branch feat/T-048-bea-releases. Commit 20b0ba0 is already on origin/main.
- src/xauusd/data/bea_releases.py reads GDP, PCE, and Core PCE from apps.bea.gov NIPA.
- Table ids come from the API description. Two matches or none stores nothing.
- No BEA_API_KEY, a blank key, or an API error: value null, status DATA UNAVAILABLE, not inserted.
- A stored value is Decimal. known_at must be timezone-aware UTC.
- Surprise is null when forecast or actual is missing. Revisions are insert-only.
- uv run pytest -q tests/data/test_bea_releases.py — 7 passed. No live key. No order call.
- Do not mark done until you confirm green CI on main.
