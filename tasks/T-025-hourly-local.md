# T-025 Local hourly report
## Goal
One local hourly report runs with the env file.
No token still prints the report and does not send.
## FR/AC ids
FR-M21-02, FR-M23-01
## Doc anchors
tasks/PLAN-FULL.md 17–18 Dec; START_HERE.md Extra tools
## Owner | Model tier | Risk tier
delivery-dev | T3 | Medium
## Depends on | Branch
T-023 | feat/T-025-hourly-local
## Files allowed to touch
src/xauusd/delivery/, tests/delivery/, justfile, START_HERE.md
## Acceptance criteria
- The only run command is `uv run --env-file .env python -m xauusd.delivery.report`, or `just report`.
- Same UTC hour does not send twice. Pause or disabled sends nothing.
- No token, or a chat outside the whitelist, prints the text and `sent=False`.
- Sections A–J stay present. A gap is DATA UNAVAILABLE. Win probability stays NOT VALIDATED.
## Out of scope
A new score rule, order send, asking for the token, rewriting a report that already passes
## Stop-and-ask triggers
Missing input, two failed attempts, or a fix that needs a trading rule.
