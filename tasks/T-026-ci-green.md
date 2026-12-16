# T-026 CI green
## Goal
The 16 Dec row is true: checks on a branch match CI.
Fix only a red check. Do not add a feature.
## FR/AC ids
FR-M28-08
## Doc anchors
tasks/PLAN-FULL.md 16 Dec; justfile recipe `check`
## Owner | Model tier | Risk tier
devops-dev | T2 | Medium
## Depends on | Branch
none | feat/T-026-ci
## Files allowed to touch
Only files a red ruff, format, mypy, policy_check, or pytest line names
## Acceptance criteria
- `uv run ruff check .`, `uv run ruff format --check .`, `uv run mypy src`, `uv run python tools/policy_check.py`, and `uv run pytest -q -x` exit 0.
- No secret is added. No trading rule is added. No order call is added.
## Out of scope
Schema, macro, news, COT, four-model, backtest, VPS password, MT5 login
## Stop-and-ask triggers
Checks are already green: stop and report that. Two failed fixes: stop. A red check that needs a new trading rule: stop.
