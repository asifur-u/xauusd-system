# T-046 Fed documents from the official feed
## Goal
Store a Federal Reserve document only when the official feed states its type. A failure stores nothing.
## FR/AC ids
Mission section 4A
## Doc anchors
docs/adr/0007-code-decides.md; docs/adr/0008-fed-chair-role.md; tasks/T-038-news-macro.md macro.fed_documents
## Owner | Model tier | Risk tier
data-dev | T2 | Medium
## Depends on | Branch
none | feat/T-046-fed-docs
## Files allowed to touch
src/xauusd/data/fed_docs.py, tests/data/test_fed_docs.py
## Source
`https://www.federalreserve.gov/feeds/press_all.xml` only. Another host is out. HTTP error, empty feed, or bad XML returns `DATA UNAVAILABLE` and inserts nothing.
## Table
`macro.fed_documents`: `doc_type` CHECK `STATEMENT`, `MINUTES`, `PROJECTION`, `SPEECH`, `TESTIMONY`. `title`, `speaker_role`, `speaker_name`, `meeting_date`, `published_at`, `source_url`, `content_hash` UNIQUE, `text_ref`. This table has no `known_at`. Do not add a column. The reader still returns a UTC `known_at`. Insert only when `published_at` is on the item.
## Acceptance criteria
- Map type only from the official title: minutes, projection or SEP, speech, testimony, FOMC statement. Anything else is skipped, not defaulted to STATEMENT.
- `speaker_role` is Chair, Vice Chair, Governor, or President only when the item says so. `speaker_name` is copied from the item. No person name is a constant in code.
- No tone row. No hawkish or dovish label. No score. No BUY or SELL.
- Tests use a fixture string. One fixture may contain a name. Production code must not supply that name. No order call.
## Out of scope
Migrations, rate-cut math, VPS, `macro.fed_tone`
## Stop-and-ask triggers
The feed URL fails and a replacement is required, or two failed attempts.
