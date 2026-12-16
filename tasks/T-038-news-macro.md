# T-038 News and macro extra
## Goal
Migration `20261217_0007` for news clusters and the remaining macro tables.
## FR/AC ids
DB-0007
## Doc anchors
docs/database.md, owner paste sections 6 and 7
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch
T-037 | feat/T-038-news-macro
## Files allowed to touch
migrations/versions/20261217_0007_news_macro.py, tests/db/test_news_macro.py
## Acceptance criteria
- Start only after T-037. Branch from that branch. Do not edit earlier migrations.
- News: `news.clusters`, `news.impacts`, `news.reactions`. No full article body.
- Macro: `macro.calendar_changes`, `macro.release_reactions`, `macro.fed_documents`, `macro.fed_tone`, `macro.dollar_data`, `macro.gold_futures`.
- No `fed_chunks` and no embedding column. pgvector waits.
- `calendar_changes` is append-only: REVOKE UPDATE, DELETE.
- Do not invent COT categories or a news score weight. Text plus CHECK. No ENUM type.
- Open a PR. Do not merge. Do not migrate the VPS.
## Out of scope
Collectors, Fed text download, embeddings
## Stop-and-ask triggers
T-037 is not ready, or two failed attempts.
