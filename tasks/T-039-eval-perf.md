# T-039 Eval, perf, screenshots
## Goal
Add migration `20261217_0008` only. Ten tables. Column list is this file. Do not look for a section 8 or 10 in `docs/`.
## FR/AC ids
DB-0008
## Doc anchors
This file.
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch
T-038 | feat/T-039-eval-perf
## Files allowed to touch
migrations/versions/20261217_0008_eval_perf.py, tests/db/test_eval_perf.py
## Already exist — do not create again
`ai.model_registry`, `ai.prompts`, `ai.prompt_sets`, `ai.model_runs`, `journal.trades`, `perf.paper_runs`, `signals.signals`, `analysis.snapshots`
## Acceptance criteria
- Branch `feat/T-039-eval-perf` from `feat/T-038-news-macro`. `down_revision` is `20261217_0007`. Do not edit earlier migrations.
- One new migration file. Text plus CHECK. No PostgreSQL ENUM. Instants are `timestamptz`.
- These are tables, not views. Do not write a win-rate query. Do not add a refresh job. Historical win probability stays `NOT VALIDATED`.
- No binary column. Open a new PR. Do not merge. Do not migrate the VPS.

### ai.consensus
`id uuid` PK. `snapshot_id uuid` references `analysis.snapshots` ON DELETE RESTRICT. `rule_version text`. `votes jsonb`. `result text` CHECK `BUY`, `SELL`, `NO TRADE`. `agree_count integer`. `available_count integer`. `veto boolean`. Unique `(snapshot_id, rule_version)`.

### ai.eval_sets
`id uuid` PK. `name text`. `version text`. Unique `(name, version)`.

### ai.eval_cases
`id uuid` PK. `set_id uuid` references `ai.eval_sets` ON DELETE RESTRICT. `case_key text`. `input_payload jsonb`. `expected jsonb`. `labeled_by text`. Unique `(set_id, case_key)`.

### ai.eval_runs
`id uuid` PK. `set_id uuid` references `ai.eval_sets` ON DELETE RESTRICT. `model_id uuid` references `ai.model_registry` ON DELETE RESTRICT. `prompt_set_id uuid` references `ai.prompt_sets` ON DELETE RESTRICT. `metrics jsonb`.

### ai.eval_results
`run_id uuid` references `ai.eval_runs` ON DELETE RESTRICT. `case_id uuid` references `ai.eval_cases` ON DELETE RESTRICT. `answer jsonb`. `passed boolean`. `note text`. PK `(run_id, case_id)`.

### journal.screenshots
`id bigint` identity PK. `trade_id bigint` references `journal.trades` ON DELETE RESTRICT. `file_ref text`. `taken_at timestamptz`. No `bytea`.

### perf.daily_metrics
PK `date date`. `signals_count integer`. `win_rate numeric(7, 4)`. `avg_r numeric(10, 4)`. `expectancy numeric(10, 4)`. `max_dd_r numeric(10, 4)`. `no_trade_days integer`.

### perf.score_bucket_stats
`rule_version text`. `bucket text` CHECK `0-59`, `60-69`, `70-79`, `80-89`, `90-100`. `n integer`. `win_rate numeric(7, 4)`. `avg_r numeric(10, 4)`. `ci_low numeric(10, 4)`. `ci_high numeric(10, 4)`. `label text`. PK `(rule_version, bucket)`. Do not add a trigger that sets `label`.

### perf.model_scorecard
`model_id uuid` references `ai.model_registry` ON DELETE RESTRICT. `period text`. `valid_rate numeric(7, 4)`. `number_error_rate numeric(7, 4)`. `direction_agree_rate numeric(7, 4)`. `cost_usd numeric(12, 2)`. `veto_useful_rate numeric(7, 4)`. PK `(model_id, period)`.

### perf.postmortems
`id bigint` identity PK. `signal_id uuid` references `signals.signals` ON DELETE RESTRICT. `reason_code text`. `lesson text`. `rule_change_proposed text`. `created_by text`. This column stores a proposal. Do not deploy a rule from it.
## Out of scope
Backtest engine, paper trading, four-model vote procedure, editing earlier migrations, VPS migrate
## Stop-and-ask triggers
A column above is missing a type you cannot take from this file, or two failed attempts. Do not stop because `docs/` has no section 10.
