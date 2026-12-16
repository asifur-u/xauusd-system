# T-028 One real report attempt
## Goal
Run the hourly report once with the env file.
No token means no send. Do not print the token.
## FR/AC ids
FR-M21-02, FR-M23-01
## Doc anchors
tasks/PLAN-FULL.md 19–20 Dec; START_HERE.md Extra tools
## Owner | Model tier | Risk tier
delivery-dev | T3 | Medium
## Depends on | Branch
T-025 | feat/T-028-real-report
## Files allowed to touch
none, unless the command raises
## Acceptance criteria
- The command is `uv run --env-file .env python -m xauusd.delivery.report`.
- `sent=False` with no token is a stop. Do not ask for the token in chat.
- `sent=True` is reported without the token, chat id, or message text that contains them.
- Do not commit `var/hourly-sent.txt`.
## Out of scope
A second send, order send, score changes, VPS login
## Stop-and-ask triggers
The command raises, two failed attempts, or a trading rule would be required.
