# Handoff — T-053
Done: `src/xauusd/ai/claim_verifier.py`. Hash at submit (`hash_submit`/`seal_submits`), reveal together (`reveal_together` rejects hash/set mismatches), snapshot check, `SUSPECT_COPY` out of `consensus_pool`. Agreement not penalized.
Not done: vote formula. No BUY/SELL. No HTTP. No equity. No order. T-052 tests untouched.
Decisions: SHA-256 of analyst+body+claims. Seals store hash only. Bodies open only after every hash matches.
Risks: High. Copy flag is verbatim body JSON, not paraphrase. Hash bind does not include `submitted_at`.
Next agent should: review (T-054). Do not invent a vote. Do not merge.
Verification: pytest 9 passed (`tests/ai/test_claim_verifier.py` + `tests/db/test_ai_claims.py`); ruff on verifier OK.
ADR-0009: hash at submit, reveal together, reject mismatches, `SUSPECT_COPY` excluded, agreement not a penalty. Confirmed.
