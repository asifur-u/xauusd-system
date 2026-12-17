# Handoff — T-040
Done: key count gate in src/xauusd/ai/gate.py. Below ai.consensus_min (config value 3) returns veto false and status DATA UNAVAILABLE. No HTTP.
Not done: vote when the count is at or above consensus_min.
Decisions: only OPENAI_API_KEY, ANTHROPIC_API_KEY, DEEPSEEK_API_KEY, GEMINI_API_KEY. Blank after strip does not count. Unreadable consensus_min raises ValueError. Enough keys raise VoteNotImplemented ("vote not implemented").
Risks: High. No model call was added. Vote rule is unspecified.
Next agent should: stop. Three-key voting is required to finish. Do not invent the vote.
