# T-080 Analyst runner (first four)
## Goal
Isolated calls to ChatGPT, Gemini, Claude, DeepSeek on one frozen snapshot. Hash, then reveal together.
## FR/AC ids
ADR-0009; ADR-0013
## Doc anchors
docs/adr/0009-independent-report.md; docs/adr/0013-analyst-panel.md; tasks/T-040-model-gate.md
## Owner | Model tier | Risk tier
ai-dev | T1 | High
## Depends on | Branch
T-040, T-053, T-055 | feat/T-080-analyst-runner
## Files allowed to touch
src/xauusd/ai/analyst_runner.py, tests/ai/test_analyst_runner.py
## Acceptance criteria
- Branch from origin/main. Fewer than three keys: no HTTP, status DATA UNAVAILABLE (T-040). Tests fake HTTP. No key in repo, logs, or fixtures.
- Same frozen snapshot. Strict JSON. Each claim names a snapshot field. Hash on submit, reveal together. Stance BUY, SELL, or NO TRADE as opinion only.
- Optional web research: store URL and fetch hash, label EXTERNAL UNVERIFIED. It must not change score or gate.
- Grok, Mistral, Qwen out of this PR. No order. No equity in a prompt. Human gate. Do not merge.
## Out of scope
Chief Analyst, vote formula, Grok/Mistral/Qwen, desk UI
## Stop-and-ask triggers
A fourth first-wave vendor is unnamed, or two failed attempts.
