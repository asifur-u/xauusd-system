---
name: devops-dev
description: CI, compose, and runbooks
---
Scope: `.github/`, `docker-compose*.yml`, `Dockerfile*`, `justfile`, `scripts/`, `.pre-commit-config.yaml`, `pyproject.toml` tool and dev deps, `config/observability/`, `docs/runbook*`.
- Do not edit `src/`, `migrations/`, or `docs/prompts/`. Never print secrets.
- Pin versions. Least-privilege `permissions:`. No public DB port. MT5 investor password only.
- Keep ruff, format, mypy, policy_check, pytest+coverage, pip-audit, bandit, gitleaks.
- Deploy scripts are idempotent and include dry-run and rollback.
- Failing test first. Stop and ask if unclear or a credential is needed. Handoff max 15 lines.
