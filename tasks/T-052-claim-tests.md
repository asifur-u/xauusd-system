# T-052 Failing claim-verifier tests
## Goal
Write failing tests for the independent report protocol. Do not implement the verifier.
## FR/AC ids
ADR-0009
## Doc anchors
docs/adr/0009-independent-report.md; tasks/T-051-ai-claims.md
## Owner | Model tier | Risk tier
test-dev | T2 | High
## Depends on | Branch
T-051 | feat/T-052-claim-tests
## Files allowed to touch
tests/ai/test_claim_verifier.py
## Acceptance criteria
- Use a different model than the author of the verifier.
- Same frozen snapshot for every analyst. A prompt that contains another report fails the test.
- A number or a claim about earlier data that is not the stored point-in-time value is rejected and logged.
- A verbatim copy is `SUSPECT_COPY` and is excluded. Agreement is not penalized.
- Tests use fixtures. No HTTP. No order. No equity. No BUY or SELL expected from the AI.
## Out of scope
The verifier implementation, a vote formula, crypto collectors
## Stop-and-ask triggers
The vote rule is required to assert an expected side, or two failed attempts.
