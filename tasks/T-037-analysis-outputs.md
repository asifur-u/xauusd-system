# T-037 Analysis outputs
## Goal
Add migration `20261217_0006` only. Eight analysis tables. Column list is this file. Do not look for a section 8 in `docs/`.
## FR/AC ids
DB-0006
## Doc anchors
This file.
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch
T-036 | feat/T-037-analysis
## Files allowed to touch
migrations/versions/20261217_0006_analysis_outputs.py, tests/db/test_analysis_outputs.py
## Already exist — do not create again
`analysis.snapshots`
## Acceptance criteria
- Branch `feat/T-037-analysis` from `feat/T-036-signal-children`. `down_revision` is `20261217_0005`. Do not edit earlier migrations.
- One new migration file. Text plus CHECK. No PostgreSQL ENUM. Instants are `timestamptz`. Prices are `numeric(18, 5)`.
- `snapshot_id uuid` references `analysis.snapshots` ON DELETE RESTRICT.
- Do not invent factor names, lens names, regime labels, or a score formula. Open a new PR. Do not merge. Do not migrate the VPS.

### analysis.technical
`id bigint` identity PK. `snapshot_id`. `symbol_id bigint` references `market.symbols` ON DELETE RESTRICT. `timeframe text`. `last_candle_time timestamptz`. `trend_state text`. `bias text` CHECK `STRONG_BULLISH`, `BULLISH`, `NEUTRAL`, `BEARISH`, `STRONG_BEARISH`. `swing_points jsonb`. `levels jsonb`. `structure_events jsonb`. `patterns jsonb`. `atr double precision`. `momentum double precision`. `volatility_regime text`. `engine_version text`. Unique `(snapshot_id, symbol_id, timeframe)`.

### analysis.factor_states
`id bigint` identity PK. `snapshot_id`. `factor_code text`. `current_value double precision`. `trend_5d double precision`. `trend_20d double precision`. `bullish_evidence jsonb`. `bearish_evidence jsonb`. `status text` CHECK `LIVE`, `DELAYED`, `STALE`, `MISSING`, `VERIFIED`. Unique `(snapshot_id, factor_code)`. No CHECK list on `factor_code`.

### analysis.fundamental
`id bigint` identity PK. `snapshot_id`. `bias text` CHECK `STRONG_BULLISH`, `BULLISH`, `NEUTRAL`, `BEARISH`, `STRONG_BEARISH`. `supporting jsonb`. `opposing jsonb`. `persistence_cycles integer`. `engine_version text`. Unique `(snapshot_id)`.

### analysis.regimes
`id bigint` identity PK. `snapshot_id`. `regime_label text`. `inflation_state text`. `growth_state text`. `policy_stance text`. `cycle_phase text`. `confidence numeric(7, 4)`. `started_at timestamptz`. `previous_regime_id bigint` NULL references `analysis.regimes` ON DELETE RESTRICT. `gold_behavior jsonb`. Unique `(snapshot_id)`. Index `(started_at)`. No CHECK on the state texts.

### analysis.quant_models
`id bigint` identity PK. `name text`. `version text`. `method text`. `input_spec jsonb`. `historical_accuracy jsonb`. `limitations text`. `created_at timestamptz`. Unique `(name, version)`.

### analysis.quant_results
`id bigint` identity PK. `snapshot_id`. `model_id bigint` references `analysis.quant_models` ON DELETE RESTRICT. `output jsonb`. `sample_size integer`. `low_sample boolean`. Unique `(snapshot_id, model_id)`.

### analysis.session_stats
`id bigint` identity PK. `snapshot_id`. `session_name text` CHECK `ASIA`, `LONDON`, `NEW_YORK`, `OVERLAP`. `high numeric(18, 5)`. `low numeric(18, 5)`. `range_to_atr double precision`. `avg_spread numeric(18, 5)`. `volume_proxy double precision`. Unique `(snapshot_id, session_name)`.

### analysis.lens_results
`id bigint` identity PK. `snapshot_id`. `lens text`. `verdict text` CHECK `SUPPORTS_BUY`, `SUPPORTS_SELL`, `NEUTRAL`, `INSUFFICIENT_DATA`. `evidence jsonb`. `model_run_id uuid` NULL references `ai.model_runs` ON DELETE RESTRICT. Unique `(snapshot_id, lens)`. No CHECK list on `lens`.
## Out of scope
Engine code, ATR math, swing rules, editing earlier migrations, VPS migrate
## Stop-and-ask triggers
A column above is missing a type you cannot take from this file, or two failed attempts. Do not stop because `docs/` has no section 8.
