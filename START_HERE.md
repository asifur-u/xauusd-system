# START_HERE — commands in order

New plan: read `docs/handoffs/PLAN-HANDOFF.md` only. Do not scan the repo.

## 0. Install once
- Cursor (cursor.com), Git, Docker Desktop, `uv` (https://docs.astral.sh/uv/), Python 3.12+
- GitHub account + empty private repo `xauusd-system`

## 1. Repo
```
unzip xauusd-system.zip && cd xauusd-system
git init -b main && git add . && git commit -m "chore: starter kit"
git remote add origin git@github.com:<you>/xauusd-system.git && git push -u origin main
```
GitHub -> Settings -> Branches: protect `main` (require PR + CI). Edit `.github/CODEOWNERS` with your username.

## 2. Local env
```
cp .env.example .env        # fill keys later, never commit
docker compose up -d        # Postgres + Redis
uv sync
# optional: uv add --dev pre-commit && uv run pre-commit install
uv run pytest && uv run ruff check . && uv run mypy src && uv run python tools/policy_check.py
```

## 3. Put specs in docs/
Export your 3 Claude Docs (requirements, plan, database) as Markdown into `docs/requirements.md`, `docs/plan.md`, `docs/database.md`. (database.md: sections 9-16 still pending.)

## 4. Open in Cursor
`cursor .` -> Settings -> Rules: confirm `.cursor/rules` loaded. Agents live in `.cursor/agents`.

## 5. First agent runs (Sprint 0)
1. Planner agent: "Read AGENTS.md + docs/plan.md Sprint 0. Update tasks/T-000-skeleton.md with a checklist." 
2. test-dev: "Write failing tests for tasks/T-001-pilot-lot-size.md in tests/risk/."
3. risk-dev: "Implement T-001 until tests pass. Show output."
4. reviewer (choose a DIFFERENT model in Cursor): "Review the diff vs AGENTS.md golden rules."
5. You: read diff, merge PR.
Parallel agents: `git worktree add ../wt-data -b feat/data-mt5` and open it in a second Cursor window.

## 6. Sprint 0 Gate
MT5 candles flowing (Windows VPS, investor password) · CI green · Telegram test message · DB migrated.
Then continue per docs/plan.md sprint by sprint.

## Daily loop
Pick task -> branch -> failing test -> implement -> checks -> PR -> reviewer agent -> CI -> you merge.
Unclear spec = agent must stop and ask. You own all High-tier merges.

## Extra tools
- `just report` — hourly report. The only command is `uv run --env-file .env python -m xauusd.delivery.report`. Do not run the module without `--env-file`.
- `just report-force` — admin request. `uv run --env-file .env python -m xauusd.delivery.report --force` sends again in the same UTC hour.
- `just hooks` — install the pre-commit hooks
- `just check` — ruff, format check, mypy, policy_check, pytest with coverage
- `just security` — bandit and pip-audit
- `just docs` — serve the docs site
- Install once: `winget install Casey.Just` and `winget install gitleaks.gitleaks`
