# Docs index

PM fills one row per FR or module. Open that heading only.

| FR/Module id | File | Heading anchor | One-line summary |
| --- | --- | --- | --- |
| AC-02 | tasks/T-011-stale.md | Acceptance criteria | Price age LIVE, DELAYED, STALE |
| FR-M23-01 | tasks/T-012-telegram.md | Acceptance criteria | Whitelist and dedupe, no send |
| FR-M12-03 | tasks/T-013-structure.md | Acceptance criteria | 5-bar fractal and Wilder ATR(14) |
| AC-07 | tasks/T-014-score.md | Acceptance criteria | Score, caps, NO TRADE below 70 |
| AC-09 | tasks/T-016-state.md | Acceptance criteria | Eleven checks and states |
| FR-M21-02 | tasks/T-017-report.md | Acceptance criteria | Hourly A-J and instant text |
| AC-22 | tasks/T-018-harden.md | Acceptance criteria | Stale, pause, duplicate, missing feed |
| FR-M27-02 | tasks/T-020-status.md | Acceptance criteria | data_status_log, text plus CHECK |
| DB-0002 | docs/database.md | Database design | First schema slice, text plus CHECK |
| ADR-0011 | docs/adr/0011-dxy-symbol.md | Decision | MT5 dollar-index symbol is DXY |
| ADR-0012 | docs/adr/0012-universe.md | Decision | Live v1 XAUUSD+XAGUSD; watchlist; per-asset PASSED |
| T-104 | tasks/T-104-multi-asset-plan.md | Work packages and dependencies | 12 assets, 40 work packages, release evidence and owner decisions |
| T-105 | tasks/T-105-private-control-room.md | Acceptance criteria | D-PANEL5 target: private login, isolated five-model analysis, Control Room and automatic Telegram |
| T-089 | tasks/T-089-sessions.md | Acceptance criteria | Owner session clocks, zoneinfo DST, overlap 4h/5h |
| T-096 | tasks/T-096-streak-cut.md | Acceptance criteria | Halve risk_percent after 3 TOOK losses, then size |
| T-066-r1 | tasks/T-066-r1-trend.md | Acceptance criteria | Strict R1 series; unknown swing time is not confirmed |
| T-067-spec | tasks/T-067-metal-specs.md | Acceptance criteria | Demo XAU/XAG specs; invalid tick is NO_TRADE |
| T-103 | tasks/T-103-mt5-server-time.md | Acceptance criteria | MT5 offset, MARKET CLOSED vs STALE, UTC candles |
| T-107 | tasks/T-107-db-rehearsal.md | Acceptance criteria | Alembic 0012 chain; isolated restore; no VPS migrate |
| T-108 | tasks/T-108-feed-batch.md | Acceptance criteria | Injected XAU/XAG/DXY/FX/volume batch; no fake ticks |
| T-109 | tasks/T-109-snapshot.md | Acceptance criteria | Append-only snapshot; same id same payload |
| T-110 | tasks/T-110-macro-batch.md | Acceptance criteria | Injected macro batch; revisions; 24h/48h/7d calendar |
| T-111 | tasks/T-111-home-gate.md | Acceptance criteria | Private Home denied without session+MFA flag |
| GATES | tasks/PLAN-FULL.md | Gates | Data, Report, Risk, Server, Security, Strategy, Paper |
| SPEC | docs/requirements.md | 1. Mission | Owner export 19 Dec 2026; 28 modules; no live order |
| PLAN | docs/plan.md | Overview | Owner plan export; gates in PLAN-FULL; 25 Dec stretch |
| SPEC-TASK | tasks/T-062-export-specs.md | Acceptance criteria | Owner export requirements.md and plan.md |
| AC-20 | tasks/T-063-backtest-engine-tests.md | Acceptance criteria | Backtest tests before engine |
| CHOSEN-C | docs/strategy-v1.md | 6. Choice | Candidate C frozen 2026-12-19; T-066 |
| D-S6CUT | tasks/BOARD.md | Today (PM) | Sprint 0-6 fail-closed cut; dates skipped |
| D-VOTE | tasks/BOARD.md | Decisions | 3 of 4 same stance; opposing evidence in report |
| ADR-0013 | docs/adr/0013-analyst-panel.md | Decision | First four + Chief veto; T-080–T-084, T-102 |
| T-080 | tasks/T-080-analyst-runner.md | Acceptance criteria | Isolated JSON analysts, hash then reveal |
| T-081 | tasks/T-081-chief-analyst.md | Acceptance criteria | Chief veto/downgrade only, Report 1..N |
| T-082 | tasks/T-082-model-vs-rule.md | Acceptance criteria | DISAGREES WITH RULE vs CHOSEN C |
| T-083 | tasks/T-083-scorecard.md | Acceptance criteria | Per-model percents; no hand-edited weight |
| T-084 | tasks/T-084-control-room.md | Acceptance criteria | Control Room page, no keys |
| T-085 | tasks/T-085-plan-tab.md | Acceptance criteria | Desk Plan tab; status from dashboard/plan.json |
| T-102 | tasks/T-102-desk-home.md | Acceptance criteria | Lean Home six fields only |
