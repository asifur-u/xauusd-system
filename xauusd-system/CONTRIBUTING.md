# Contributing
1. Pick a task from `tasks/` (or create via planner).
2. `git checkout -b feat/<FR-id>-name` (use `git worktree add ../wt-name` for parallel agents).
3. Failing test -> implement -> `uv run ruff check . && uv run mypy src && uv run python tools/policy_check.py && uv run pytest`.
4. Open PR with the template. Reviewer agent (different model) + CI + human approval.
Risk tiers: **High** (risk/, db migrations, ai prompts, secrets) = human review mandatory. **Medium** = reviewer agent + human skim. **Low** (docs, tests) = CI + reviewer.
