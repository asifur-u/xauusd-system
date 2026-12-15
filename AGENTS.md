# AGENTS.md — XAUUSD (MANUAL TRADING ONLY)

Read this first. Path constraints are in `.cursor/rules/`. This file is the workflow.

## Golden rules
1. MANUAL TRADING ONLY. No code may place, modify, or close broker orders. No `order_send`, no trade endpoints.
2. Code decides, AI only opines. Scores, lot, SL/TP are deterministic. AI may only veto or comment.
3. Money and risk use `Decimal`. Never `float` in `src/xauusd/risk`, `signals`, `validation`.
4. UTC only. No naive datetimes. Use `datetime.now(UTC)`.
5. No guessing. Missing or stale data => `DATA UNAVAILABLE`, never a fabricated number.
6. Secrets only from env or a secret manager. Never in code, prompts, Telegram, or logs.
7. No account equity or broker credentials in any AI prompt.
8. Signal Quality Score is not a win probability. Historical Win Probability = `NOT VALIDATED` until proven.
9. Every signal is reproducible: signal -> snapshot -> model_runs -> config/strategy/prompt versions.
10. Append-only audit tables. No UPDATE/DELETE on audit data.

## Workflow
FR -> task file -> failing test (test-dev) -> implement -> reviewer (different model) -> CI -> human merge.
One task, one branch, one PR: `feat/<FR-id>-short-name`, under 400 lines. Unclear spec: stop. Never invent a trading rule.
Packages: `src/xauusd/{data,ops,analysis,signals,risk,validation,ai,delivery,db}`. Handoffs: `docs/handoffs/`.
Done when tests, ruff, mypy strict, and policy_check are clean, plus a handoff and the PR template.
Use `just lint` and `just test`.

## Token discipline
- Read only files named in the task plus doc sections linked from `docs/INDEX.md`. No repo scans. Do not re-read a file.
- `rg` before opening a file. Never paste whole files.
- Replies max 15 lines. Test/lint output: last 20 lines (`pytest -q -x`, `ruff --output-format=concise`).
- One task = one fresh chat. Handoff note max 15 lines.
- Missing input or 2 failed attempts: stop and ask in one message.
- Max 2 agents in parallel, each on its own branch/worktree. Never two agents on `main`.
- Tiers: T1 planner, pm, risk-dev, db-dev, ai-dev, reviewers. T2 signal-dev, data-dev, test-dev, devops-dev. T3 docs-dev, delivery-dev, simple edits. test-dev and reviewers use a different model than the author.
