# T-037 Analysis outputs
## Goal
Migration `20261217_0006` for analysis outputs tied to a snapshot.
## FR/AC ids
DB-0006
## Doc anchors
docs/database.md, owner paste section 8.1
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch
T-036 | feat/T-037-analysis
## Files allowed to touch
migrations/versions/20261217_0006_analysis_outputs.py, tests/db/test_analysis_outputs.py
## Acceptance criteria
- Start only after T-036. Branch from that branch. Do not edit earlier migrations.
- Tables: `analysis.technical`, `analysis.factor_states`, `analysis.fundamental`, `analysis.regimes`, `analysis.quant_models`, `analysis.quant_results`, `analysis.session_stats`, `analysis.lens_results`.
- Each result row references `analysis.snapshots`. Unique per snapshot and its natural key.
- Lens verdict is only SUPPORTS_BUY, SUPPORTS_SELL, NEUTRAL, INSUFFICIENT_DATA.
- Do not invent factor names, lens names, or a score formula. `factor_code` and `lens` stay text.
- Indicator values may be double precision. Money and price stay numeric. Text plus CHECK. No ENUM type.
- Open a PR. Do not merge. Do not migrate the VPS.
## Out of scope
Engine code, ATR, swing rules
## Stop-and-ask triggers
T-036 is not ready, or two failed attempts.
