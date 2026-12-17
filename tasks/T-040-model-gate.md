# T-040 Four-model key gate
## Goal
If fewer than three provider keys are set, do not call a model. The AI section stays DATA UNAVAILABLE.
## FR/AC ids
AI-GATE
## Doc anchors
config/config.yaml `ai.consensus_min`, .env.example keys
## Owner | Model tier | Risk tier
ai-dev | T1 | High
## Depends on | Branch
none | feat/T-040-model-gate
## Files allowed to touch
src/xauusd/ai/gate.py, tests/ai/test_gate.py
## Acceptance criteria
- Read only `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `DEEPSEEK_API_KEY`, `GEMINI_API_KEY`.
- A blank key does not count. `consensus_min` comes from config and is 3.
- Below that count: no HTTP call, veto false, status `DATA UNAVAILABLE`.
- At or above that count: stop and ask. Do not invent the vote.
- Tests use empty strings. Do not print a key. No order call. No equity in any prompt.
## Out of scope
Model HTTP, news, COT, backtest
## Stop-and-ask triggers
Three keys are present, the vote rule is needed, or two failed attempts.
