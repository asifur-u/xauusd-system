# Local runbook

## Prerequisites
Docker Desktop, `uv`, Python 3.12+.

## Environment
1. `cp .env.example .env` and set secrets in `.env` only. Never commit `.env`.
2. Optional: set `POSTGRES_PASSWORD` in `.env`; compose defaults to `devpass` for local-only use.

## Services
```powershell
docker compose up -d
docker compose ps
```
Postgres listens on `127.0.0.1:5435` (not `0.0.0.0`). Redis on `127.0.0.1:6379`.

## Config
Edit `config/config.yaml` (versioned, no secrets):
- `ops.timezone` is `UTC` for storage and scheduling.
- `ops.pause` defaults to `false`. Set `true` to idle the system until cleared.

## App checks
```powershell
uv sync
just check
```