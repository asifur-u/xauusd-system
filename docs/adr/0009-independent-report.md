# ADR-0009: Independent report protocol
Status: accepted
## Context
Analysts can copy each other or cite a number that was not in the snapshot. Agreement by itself is not a fault. The code already decides the trade. The AI may only veto or comment.
## Decision
Every analyst, including AI models and the code engine, gets the same frozen snapshot and never sees another report. Each submits strict JSON. Every claim names the snapshot field it uses. The submit is hashed, then all submits are revealed together. Code checks every number and every claim about earlier data against the stored point-in-time value. A mismatch is rejected and logged as a discrepancy that the report shows. A verbatim copy is `SUSPECT_COPY` and is out of consensus. Agreement is not penalized. Code computes consensus. The AI does not.
## Consequences
New tables `ai.claims` and `ai.discrepancies`, a verifier, and tests. No broker order. No equity in a prompt. The vote rule stays unspecified until the owner names it. No model call is added by this ADR.
