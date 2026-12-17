# Handoff — T-052
Done: failing tests in tests/ai/test_claim_verifier.py (ADR-0009). 8 failed: no xauusd.ai.claim_verifier.
Not done: verifier. No vote formula. No BUY/SELL asserted.
Decisions: FrozenSnapshot(fields, known_at); Claim(path, claimed_text); AnalystSubmit(analyst, body, claims, submitted_at). build_prompts, check_prompt_independence / PromptLeakError, verify_submit, classify_copies, consensus_pool. Later identical body is SUSPECT_COPY; same claims with different comments stay OK. Discrepancies: path, claimed_text, stored_text, known_at. Fixtures only.
Risks: High. Module is unspecified until ai-dev lands it. Do not invent a vote.
Next agent should: implement src/xauusd/ai/claim_verifier.py to these tests. No HTTP, no order, no equity, no live key. Do not expect a trade side.
