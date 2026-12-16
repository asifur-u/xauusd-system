set windows-shell := ["powershell.exe", "-NoLogo", "-Command"]

up:
    docker compose up -d

down:
    docker compose down

sync:
    uv sync --all-groups

check: lint types policy test

lint:
    uv run ruff check . --output-format=concise
    uv run ruff format --check .

fmt:
    uv run ruff format .
    uv run ruff check --fix .

types:
    uv run mypy src

policy:
    uv run python tools/policy_check.py

test:
    uv run pytest -q -x

security:
    uv run bandit -r src -q
    uv run pip-audit

docs:
    uv run --group docs mkdocs serve

hooks:
    uv run pre-commit install

# Hourly report. Always pass --env-file. Do not run this module without it.
report:
    uv run --env-file .env python -m xauusd.delivery.report

# Admin request only. Sends again in the same UTC hour.
report-force:
    uv run --env-file .env python -m xauusd.delivery.report --force
