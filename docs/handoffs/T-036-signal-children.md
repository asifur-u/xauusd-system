# T-036 signal children

- Branch `feat/T-036-signal-children` from `170cbec`. Revision `20261217_0005` revises `20261217_0004`.
- Tables: `signals.score_components`, `signals.green_checks`, `signals.evidence`, `signals.invalidations`, `signals.risk_plans`, `signals.alerts`.
- `signal_id` is `uuid` and references `signals.signals (id)` ON DELETE RESTRICT. No new `signals`, `signal_events`, or `outcomes`.
- Text plus CHECK. No ENUM. Times are `timestamptz`. No float and no equity column. Evidence column `"text"`.
- `uv run pytest tests/db/test_signal_children.py -q` — 5 passed. Ruff clean on the new files.
- REVOKE UPDATE, DELETE on all six. Downgrade drops only those tables. No VPS migrate. PR base is `feat/T-035-market`.
