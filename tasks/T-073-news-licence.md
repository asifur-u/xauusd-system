# T-073 News headlines (licence first)
## Goal
Licence check, then headlines with URL, hash, dedupe. No full article body until the owner confirms the licence.
## FR/AC ids
AC-03; FR-M news
## Doc anchors
docs/requirements.md (missing); tasks/PLAN-FULL.md Blocked until the owner acts
## Owner | Model tier | Risk tier
data-dev | T2 | High
## Depends on | Branch
T-062 | feat/T-073-news-licence
## Files allowed to touch
src/xauusd/data/news_headlines.py, tests/data/test_news_headlines.py
## Acceptance criteria
- BLOCKED: SPEC until requirements.md exists. BLOCKED: OWNER until the owner confirms a news licence.
- No full body. Hash and dedupe only. Human gate. Do not merge. No order.
## Out of scope
12 news questions, vote, scraping a body
## Stop-and-ask triggers
Licence not confirmed. Do not fetch headlines.
