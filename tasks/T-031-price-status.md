# T-031 Report price status
## Goal
The hourly report reads the terminal tick age. A missing terminal stays DATA UNAVAILABLE.
## FR/AC ids
AC-02
## Doc anchors
tasks/T-011-stale.md, tasks/T-021-mt5.md
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch
T-021 | feat/T-031-price-status
## Files allowed to touch
src/xauusd/data/mt5_candles.py, src/xauusd/delivery/report.py, tests/data/test_mt5_candles.py, tests/delivery/test_hourly_local.py, var/hourly-sent.txt (git rm --cached only)
## Acceptance criteria
- `symbol_select` before the tick read. Age over 15 minutes is STALE. STALE is not green.
- Report stays NO TRADE. LIVE or VERIFIED and not paused can be WATCH. Otherwise BLOCKED.
- Do not print login, server, password, bid, ask, balance, or equity.
- No order call. No Telegram send.
- Untrack `var/hourly-sent.txt`. Do not delete the local file. Do not commit schema files.
- Tests, ruff, and mypy on the touched files are clean. Open a PR. Do not merge.
## Out of scope
Schema, collectors, desk, VPS
## Stop-and-ask triggers
Missing input, unclear spec, or two failed attempts.
