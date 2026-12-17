# Handoff — T-052
Done: tests/ai/test_claim_verifier.py plus src/xauusd/ai/claim_verifier.py. 8 passed.
Not done: vote formula. No BUY/SELL. No model call.
Decisions: same snapshot text per analyst; PromptLeakError if a foreign report is inside the prompt. Claim mismatch or a comment number absent from stored values is a discrepancy and accepted is false. Later identical JSON body is SUSPECT_COPY and leaves consensus_pool. Different comments stay OK.
Risks: High. Copy detection is body equality, not paraphrase.
Next agent should: review. Do not add a vote side.
Verification: pytest 8 passed; ruff, mypy, policy_check OK.
