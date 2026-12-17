# Handoff — T-055
Done: `tests/ai/test_claim_verifier.py`. Hash bind (body+claims, not time), seal stores hash only, reveal together, tampered body fails. T-052 cases still pass.
Not done: vote formula. Verifier untouched. No BUY/SELL. No HTTP. No equity. No order. No merge.
Decisions: SHA-256 of analyst+body+claims. Incomplete seal set fails reveal. Fixtures only.
Risks: High. Hash bind does not include `submitted_at`.
Next agent should: review. Do not invent a vote. Do not merge.
Verification: pytest 12 passed (`tests/ai/test_claim_verifier.py`).
Branch: `feat/T-055-hash-reveal-tests` from `fdabc2e`.
