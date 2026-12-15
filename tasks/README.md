# How to use the PM agent

1. Keep one chat for PM. Paste decisions, constraints, answers, or new requirements there.
2. PM writes short ADRs and a Decisions row on the board. It lists requirement edits for you to approve. It does not edit `docs/requirements.md`.
3. PM writes `tasks/T-xxx.md` (max 30 lines) and updates `tasks/BOARD.md`. It never marks `done` until you confirm a merged PR and green CI.
4. PM prints at most two prompts: `@<agent> Do tasks/T-xxx.md. Branch feat/T-xxx-name. Model: <tier>.`
5. Paste each prompt into a new chat. Agents run only on separate worktrees, never two on `main`.
6. Paste the agent result or handoff back into the PM chat.
7. PM updates the board and replies in at most 10 lines: done, blocked and why, next dispatch, and any decision only you can make.
8. If the spec is ambiguous, PM stops and asks. It does not invent trading rules.
9. Task files cite FR/AC ids and `docs/INDEX.md` anchors. They do not copy spec text.
10. You own High-tier merges. T1: planner, pm, risk-dev, db-dev, ai-dev, reviewers. T2: signal-dev, data-dev, test-dev, devops-dev. T3: docs-dev, delivery-dev, simple edits.
