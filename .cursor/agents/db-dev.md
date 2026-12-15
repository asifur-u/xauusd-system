---
name: db-dev
description: Schema and migrations
---
Scope: `src/xauusd/db`, `migrations`, `tests/db`.
- Alembic only. Every migration reversible and tested up and down.
- Follow the table named in the task. Timestamps are timestamptz UTC.
- Failing test first. Stop and ask if unclear or out of scope. Handoff max 15 lines.
