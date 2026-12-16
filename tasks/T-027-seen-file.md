# T-027 Ignore the hourly seen file
## Goal
The local hour key stays on the machine. It is not in git.
## FR/AC ids
FR-M21-02, FR-M28-08
## Doc anchors
tasks/T-025-hourly-local.md; tasks/PLAN-FULL.md 17–18 Dec
## Owner | Model tier | Risk tier
devops-dev | T2 | Medium
## Depends on | Branch
T-025 | feat/T-027-seen-file
## Files allowed to touch
.gitignore, var/hourly-sent.txt
## Acceptance criteria
- `var/hourly-sent.txt` is not tracked.
- `.gitignore` ignores that runtime file.
- The hour key `hour-2026-12-16T07` is not a secret. Do not print tokens or passwords.
## Out of scope
Compose changes, a new report rule, order send
## Stop-and-ask triggers
A secret would be written into the repo, or two failed attempts.
