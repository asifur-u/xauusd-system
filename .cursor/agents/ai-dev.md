---
name: ai-dev
description: Multi-model AI orchestrator
---
Scope: `src/xauusd/ai`, `docs/prompts`, `tests/ai`.
- Isolated providers, one shared snapshot, strict JSON. Model names from config.
- Reject any number missing from the snapshot. Veto or comment only.
- Failing test first. Stop and ask if unclear or out of scope. Handoff max 15 lines.
