# T-055 Hash and reveal tests
## Goal
Lock hash-at-submit and reveal-together. Do not change the verifier.
## FR/AC ids
ADR-0009
## Doc anchors
docs/adr/0009-independent-report.md; src/xauusd/ai/claim_verifier.py
## Owner | Model tier | Risk tier
test-dev | T2 | High
## Depends on | Branch
T-053 | feat/T-055-hash-reveal-tests
## Files allowed to touch
tests/ai/test_claim_verifier.py
## Acceptance criteria
- Branch from `feat/T-053-claim-verifier` (commit that has `hash_submit`). Different model than the verifier author.
- Tests for: seal stores hash only; reveal together after every hash matches; a tampered body fails reveal; T-052 cases still pass.
- Fixtures only. No HTTP. No order. No equity. No BUY or SELL.
- Do not edit `src/xauusd/ai/claim_verifier.py`. Do not invent a vote. Do not merge.
## Out of scope
Vote formula, crypto collectors, DXY
## Stop-and-ask triggers
`hash_submit` is missing on that branch, or two failed attempts.
