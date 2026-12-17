# T-039 handoff
- Branch `feat/T-039-eval-perf`. Migration `20261217_0008`, parent `20261217_0007`.
- Ten tables: `ai.consensus`, `ai.eval_sets`, `ai.eval_cases`, `ai.eval_runs`, `ai.eval_results`, `journal.screenshots`, `perf.daily_metrics`, `perf.score_bucket_stats`, `perf.model_scorecard`, `perf.postmortems`.
- Text plus CHECK. No ENUM, view, bytea, float, win-rate query, refresh job, or label trigger.
- FKs ON DELETE RESTRICT to committed PKs: snapshots/model_registry/prompt_sets/signals uuid; journal.trades bigint identity.
- `tests/db/test_eval_perf.py` source-inspects SQL. No live Postgres. pytest 4 passed. ruff clean.
- Downgrade drops only these ten, children before parents. Earlier migrations not edited in this commit.
- Do not merge. Do not alembic upgrade a VPS. `rule_change_proposed` is stored only.
