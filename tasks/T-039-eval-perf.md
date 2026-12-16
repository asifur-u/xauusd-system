# T-039 Eval, perf, screenshots
## Goal
Migration `20261217_0008` for AI eval, perf rows, and journal screenshots.
## FR/AC ids
DB-0008
## Doc anchors
docs/database.md, owner paste sections 8.2 and 10
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch
T-038 | feat/T-039-eval-perf
## Files allowed to touch
migrations/versions/20261217_0008_eval_perf.py, tests/db/test_eval_perf.py
## Acceptance criteria
- Start only after T-038. Branch from that branch. Do not edit earlier migrations.
- AI: `ai.consensus`, `ai.eval_sets`, `ai.eval_cases`, `ai.eval_runs`, `ai.eval_results`.
- Journal: `journal.screenshots` with `file_ref` only. No binary in the database.
- Perf columns only, as tables: `perf.daily_metrics`, `perf.score_bucket_stats`, `perf.model_scorecard`, `perf.postmortems`.
- Do not invent the win-rate query. Do not add a refresh job. Historical win probability stays NOT VALIDATED.
- `postmortems.rule_change_proposed` is a proposal column, not a deploy.
- Text plus CHECK. No ENUM type. Open a PR. Do not merge. Do not migrate the VPS.
## Out of scope
Backtest engine, paper trading, four-model vote procedure
## Stop-and-ask triggers
T-038 is not ready, or two failed attempts.
