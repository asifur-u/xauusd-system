# T-051 Claim and discrepancy tables
## Goal
Add `ai.claims` and `ai.discrepancies` only. No verifier and no model call.
## FR/AC ids
ADR-0009
## Doc anchors
docs/adr/0009-independent-report.md
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch
none | feat/T-051-ai-claims
## Files allowed to touch
one new migration, tests/db/test_ai_claims.py
## Acceptance criteria
- Branch from main. `down_revision` is the current head. Do not edit earlier migrations.
- Text plus CHECK. No PostgreSQL ENUM. Instants are `timestamptz`.
- `ai.claims`: snapshot ref, analyst, strict JSON body, per-claim snapshot refs, submit hash, submit time, copy flag CHECK `OK` or `SUSPECT_COPY`.
- `ai.discrepancies`: claim ref, path, claimed text, stored text, known_at. Append-only: REVOKE UPDATE, DELETE.
- A claim references the snapshot ON DELETE RESTRICT. A discrepancy references the claim ON DELETE RESTRICT.
- No equity column. No order. Do not migrate the VPS.
## Out of scope
Verifier, consensus math, crypto collectors
## Stop-and-ask triggers
A column above has no type you can take from this file, or two failed attempts.
