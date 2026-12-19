# T-081 Chief Analyst
## Goal
Chief reads verified claims only, blind-labelled Report 1..N. Veto or downgrade. Never create or upgrade a trade.
## FR/AC ids
ADR-0007; ADR-0013
## Doc anchors
docs/adr/0013-analyst-panel.md; docs/adr/0007-code-decides.md
## Owner | Model tier | Risk tier
ai-dev | T1 | High
## Depends on | Branch
T-080 | feat/T-081-chief-analyst
## Files allowed to touch
src/xauusd/ai/chief.py, tests/ai/test_chief.py, config/config.yaml
## Acceptance criteria
- Stage 1. Branch from origin/main. Chief model id comes from config. Do not hardcode which vendor is strongest.
- Under three analyst reports: no Chief call, code-only report, DATA UNAVAILABLE for Chief.
- Input is verified claims only, labels Report 1..N, never another model’s name. Output: agree/differ summary. Veto or downgrade only.
- Must not emit a new BUY/SELL or raise a score. Tests fake HTTP. No key in files. Human line-by-line review. Do not merge.
## Out of scope
Vote formula, scorecard tables, desk Control Room, Grok/Mistral/Qwen
## Stop-and-ask triggers
Config has no chief model key. Do not pick a vendor.
