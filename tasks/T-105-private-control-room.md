# T-105 — Private Control Room and five independent reports
## Goal
One authenticated owner can trace an automatic hourly digest to five independent opinions and the code decision. Planned, not live.
## FR/AC ids
AC-08–18, AC-22–24; requirements §§23–26, 29, 32–33; ADR-0007/0009/0012; Board D-PANEL5.
## Owner | Model tier | Risk tier
pm | T1 | High. Contract only; split by T-104 package before implementation. Do not count as another package.
## Depends on | Branch
SNAP + owner opt-in for external calls | `feat/T-105-private-control-room` (proposed); no production activation.
## Files allowed to touch
Planning documents only. Each child task specifies its own files, independent negative tests and review.
## Acceptance criteria
- HOME → SEC: devops-dev + delivery-dev sequentially. Owner-only managed login with MFA over HTTPS; deny by default at server for pages, APIs, exports, history and direct links. No public static bypass. Secure session cookies, expiry, revocation, logout, rate limits, CSRF protection and redacted audit. Test logged-out, wrong user, expired session and logout before preview.
- AI: ai-dev. Freeze one instrument/as-of UTC snapshot per run. ChatGPT, Claude, Grok, Gemini and DeepSeek each produce their own thesis, evidence references, counterargument, uncertainty, invalidation and stance as opinion. Never send account equity or credentials.
- Give each analyst only the frozen market data and its instructions. Separate contexts, storage permissions and retries; no peer outputs, prior summaries, shared chat memory, logs, tools or dashboard readback, even after reveal. Research outside the snapshot is EXTERNAL UNVERIFIED and cannot gate.
- Preflight all five providers, separate non-participating Chief and spend ceiling. Fail closed if not configured. Seal submissions append-only with run, analyst, snapshot, model and prompt versions, hash and UTC time. Retries cannot replace a sealed result.
- Until complete show statuses only. Code requires exactly one valid submission per named analyst for this run, validates claims and flags discrepancies and SUSPECT_COPY. Agreement alone is fine. A duplicate cannot fill another slot. Disclose verified reports together only to the authenticated owner.
- Only after five valid reports: a separate Chief receives anonymous, code-verified aggregate evidence and disagreement, never individual reports, identities or raw text. Return supporting/opposing reasons and veto/comment only. No analyst doubles as Chief. Code computes consensus only under an approved versioned policy; no five-way threshold is defined.
- RULE → DESK: show 0–5 receipt and validation states, snapshot age, conflicts, Chief note, all 11 checks, code verdict, blockers and next review UTC. AI cannot promote, change score/lot/SL/TP or order. Stage 1 NO TRADE; ten crypto assets research only. Stage 2 requires separate asset PASSED, approved policy, fresh checks and manual execution.
- T-106: one English “Why take or skip this trade?” disclosure for the owner. Each opinion explains its stance, opposing case and reconsideration conditions. Link cited news to claims with original URL, publisher, published/known UTC. Chief summarizes verified aggregate evidence and conflicts; code gives the actual blockers.
- Show independently calculated net TP1/TP2 scenarios and SL downside in account currency after spread, slippage and commission, never a guaranteed outcome. Only closed TOOK fills are realized. Only a pre-existing valid skipped setup with sufficient later history may show a separate hypothetical replay. No retrospective entry for NO TRADE, ambiguous fills or missing costs. Never mix either result into the original evidence.
- REPORT → SEND: at UTC minute 0, one scheduled cycle per hour, even when logged out. By configured deadline publish one English A–J digest to an explicitly allowed private Telegram destination. Include run ID, time, status, reasons, disagreement, next update and login-protected link; no public access tokens, raw reports, secrets or equity.
- Missing key, timeout, invalid report, budget exhaustion, missing Chief or stale input: no affirmative verdict. Show affected fields as DATA UNAVAILABLE and send code-only NO TRADE with reasons. No delayed second verdict. Respect pause/disabled and missing destination: log suppression without sending.
- DRY: test five distinct private sentinel strings never reach another model on first call, retry or next run. Test reordered/late/wrong-snapshot submissions, copied answers, Chief failure/veto, stale data and 5/5 bullish with a failed check → NO TRADE.
- Test concurrent workers, restart, Telegram `ok=false`, uncertain delivery and access after logout. Persist delivery state per destination/hour; reconcile unknown outcomes before resend. Require 48 hourly slots reconciled, no unexplained duplicate, and matching desk/digest snapshot IDs.
## Out of scope
Trade execution, public signup, exposing reports between models, guessed voting weights, infrastructure changes or real sends in tests.
## Stop-and-ask triggers
Require owner sign-off on identities, deadline, spending, provider configuration, private audience and any five-way policy before activation. No secrets in chat. High: independent review, human line-by-line approval, no automatic merge.
