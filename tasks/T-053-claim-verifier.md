# T-053 Claim verifier
## Goal
Verify claims against the frozen snapshot. Code computes consensus. AI is veto only.
## FR/AC ids
ADR-0009
## Doc anchors
docs/adr/0009-independent-report.md; tasks/T-052-claim-tests.md
## Owner | Model tier | Risk tier
ai-dev | T1 | High
## Depends on | Branch
T-052 | feat/T-053-claim-verifier
## Files allowed to touch
src/xauusd/ai/claim_verifier.py
## Acceptance criteria
- Make the T-052 tests pass. Do not change those tests to fit a weaker rule.
- Hash at submit. Reveal together. Reject mismatches. Log discrepancies for the report.
- `SUSPECT_COPY` is excluded. Agreement is not a penalty.
- Do not invent the vote. Do not emit BUY or SELL. No HTTP. No equity in a prompt. No order.
## Out of scope
New tables, crypto collectors, a consensus formula that picks a side
## Stop-and-ask triggers
The tests need a side, or two failed attempts.
