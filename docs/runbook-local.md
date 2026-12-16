# Local runbook

## Prerequisites
Docker Desktop, `uv`, Python 3.12+.

## Environment
1. `cp .env.example .env` and set secrets in `.env` only. Never commit `.env`.
2. Set `POSTGRES_PASSWORD` in `.env`. Compose refuses to start without it. No password default in the repo.

## Services
```powershell
docker compose up -d
docker compose ps
```
Postgres listens on `127.0.0.1:5435` (not `0.0.0.0`). Redis on `127.0.0.1:6379`.

## VPS staging (Windows)
Ask for the host name only. Never write the VPS password, RDP secret, or any token into the repo, chat, or logs. Secrets stay in `.env` on the box.

1. Install Docker. Clone this repo. `cp .env.example .env` and fill keys on the VPS only.
2. Dry-run (no containers started):
```powershell
docker compose config
docker compose up --dry-run
```
Confirm the Postgres port mapping is `127.0.0.1:5435:5432`, not `0.0.0.0`.
3. Start (idempotent). Re-running `up -d` does not recreate healthy containers:
```powershell
docker compose up -d
docker compose ps
```
4. Rollback stops containers and keeps the `pgdata` volume:
```powershell
docker compose down
```

## Config
Edit `config/config.yaml` (versioned, no secrets):
- `ops.timezone` is `UTC` for storage and scheduling.
- `ops.pause` defaults to `false`. Set `true` to idle the system until cleared.

## App checks
```powershell
uv sync
just check
```