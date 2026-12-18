# T-071 BOS CHoCH FVG PDH PDL PWH PWL
## Goal
Closed-candle structure labels: BOS, CHoCH, FVG, PDH, PDL, PWH, PWL. No entry rule.
## FR/AC ids
FR-M12; AC-03–07 technical
## Doc anchors
docs/requirements.md (missing); docs/adr/0003-swing-fractal.md; tasks/T-013-structure.md
## Owner | Model tier | Risk tier
signal-dev | T2 | High
## Depends on | Branch
T-013, T-062 | feat/T-071-structure-bos
## Files allowed to touch
src/xauusd/signals/structure_levels.py, tests/signals/test_structure_levels.py
## Acceptance criteria
- BLOCKED: SPEC until `docs/requirements.md` exists (T-062). Do not invent definitions.
- Branch from origin/main. Closed bars only. Human gate. Do not merge. No BUY/SELL. No order.
## Out of scope
CHOSEN, score change, other timeframes' entry
## Stop-and-ask triggers
Requirements file missing or a label is unnamed.
