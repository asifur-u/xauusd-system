# Handoff — chore/devops-tooling

Done: devops-dev agent, CI test+security, CodeQL v4.39.7, Dependabot, pre-commit, justfile, issue templates, editorconfig, gitattributes, SECURITY.md, mkdocs.yml, docs/README.md, START_HERE extra tools.
Not done: `just docs` cannot build until docs/requirements.md, docs/plan.md, and docs/database.md exist. Coverage fail_under stays 0 until src/xauusd/risk is tested.
Decisions: docs deps are the `docs` group; `just docs` runs `uv run --group docs mkdocs serve`. CI permissions are contents:read. CodeQL adds security-events:write. Python CodeQL uses build-mode none.
Risks: docker-compose still publishes port 5432. Closing it was out of this task.
Next agent should: do not print secrets. Raise the coverage gate to 90 when risk tests land.
