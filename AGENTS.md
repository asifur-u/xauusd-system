# AGENTS.md — XAUUSD AI Trading Intelligence (MANUAL TRADING ONLY)

Read this first. Every agent (Cursor, CI reviewer, human) follows it.

## Golden rules (never break)
1. **MANUAL TRADING ONLY.** No code may place, modify or close broker orders. No `order_send`, no trade endpoints.
2. **Code decides, AI only opines.** Scores, lot size, SL/TP are deterministic code. AI may only veto / comment.
3. **Money & risk = `Decimal`.** Never `float` in `src/xauusd/risk`, `signals`, `validation`.
4. **UTC only.** No naive datetimes. Use `datetime.now(UTC)`.
5. **No guessing.** Missing/stale data => `DATA UNAVAILABLE`, never a fabricated number.
6. **Secrets** only from env / secret manager. Never in code, prompts, Telegram, logs.
7. **No account equity / broker credentials in any AI prompt.**
8. **Signal Quality Score is NOT a win probability.** Historical Win Probability = `NOT VALIDATED` until proven.
9. **Every signal is reproducible:** signal -> snapshot -> model_runs -> config/strategy/prompt versions.
10. **Append-only audit tables.** No UPDATE/DELETE on audit data.

## Workflow (spec-first)
FR ID in `docs/requirements.md` -> task file in `tasks/` -> planner -> failing test (test-dev) -> implementation (dev agent) -> reviewer (different model) -> CI green -> human merge.
- One task = one branch = one PR. Branch: `feat/<FR-id>-short-name`.
- Small PRs (< 400 lines). Include test output in the PR.
- Unclear spec => STOP and ask. Never invent a trading rule.

## Token discipline
- Read only the files named in your task file plus the exact doc sections it links (use `docs/INDEX.md` to find line ranges). Never scan the whole repo or re-read a file you already read.
- Use targeted search (`rg`) before opening any file. Do not paste whole files in replies.
- Replies: max 15 lines. Show only the last 20 lines of test/lint output, and the full output only on failure.
- One task = one fresh chat. Do not carry old context. Handoff notes max 15 lines.
- If a required input is missing, stop and ask in one message. Do not guess or explore.
- Task files must reference FR/AC ids and section anchors, never copy spec text.
- Model tiers: T1 = strongest reasoning (planner, pm, risk-dev, db-dev, ai-dev, reviewers). T2 = strong (signal-dev, data-dev, test-dev, devops-dev). T3 = fast/cheap (docs-dev, delivery-dev, simple edits). test-dev must use a different model than the dev agent it tests; reviewers a different model than the author.
- Run at most 2 agents in parallel, and only on separate git worktrees/branches. Never two agents on `main`.

## Layout
`src/xauusd/{data,ops,analysis,signals,risk,validation,ai,delivery,db}` — agents only touch their own package (see `.cursor/agents/`).
`docs/` specs & ADRs. `tasks/` task files. `docs/handoffs/` agent handoff notes.

## Commands
```
uv sync
uv run ruff check . && uv run ruff format --check .
uv run mypy src
uv run python tools/policy_check.py
uv run pytest
```

## Definition of Done
Tests pass, ruff + mypy strict clean, policy_check clean, docs/ADR updated if a decision changed, handoff note written, PR template completed.
