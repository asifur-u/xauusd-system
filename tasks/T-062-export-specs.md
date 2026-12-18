# T-062 Export requirements and plan
## Goal
Owner exports Claude Docs into `docs/requirements.md` and `docs/plan.md` and commits them. Spec-dependent tasks stay blocked until both files exist.
## FR/AC ids
START_HERE.md step 3
## Doc anchors
START_HERE.md; tasks/PLAN-FULL.md Stage 1 work
## Owner | Model tier | Risk tier
docs-dev | T3 | Medium
## Depends on | Branch
none | feat/T-062-export-specs
## Files allowed to touch
docs/requirements.md, docs/plan.md, docs/INDEX.md
## Acceptance criteria
- Both files exist on a branch from origin/main. PM does not invent FR text.
- Until merged, T-071 through T-076 stay BLOCKED: SPEC.
- No secrets. No broker order. Do not merge.
## Out of scope
Editing ADRs, strategy-v1 CHOSEN, code
## Stop-and-ask triggers
Owner has not exported the docs. Status stays BLOCKED: OWNER.
