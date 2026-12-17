# T-037 handoff
- Branch: feat/T-037-analysis from feat/T-036-signal-children. Migration 20261217_0006 revises 20261217_0005.
- Eight tables: analysis.technical, factor_states, fundamental, regimes, quant_models, quant_results, session_stats, lens_results.
- Text plus CHECK. No ENUM. analysis.snapshots was not recreated. PKs confirmed: snapshots.id uuid, symbols.id bigint, model_runs.id uuid.
- snapshot_id uuid NOT NULL REFERENCES analysis.snapshots (id) ON DELETE RESTRICT on every table except quant_models.
- double precision only: atr, momentum, current_value, trend_5d, trend_20d, range_to_atr, volume_proxy. Prices numeric(18, 5). confidence numeric(7, 4).
- Tests: uv run pytest -q tests/db/test_analysis_outputs.py — 5 passed. ruff clean on the new files. No VPS migrate.
