# T-038 News and macro extra
## Goal
Add migration `20261217_0007` only. Nine tables. Column list is this file. Do not look for a section 6 or 7 in `docs/`.
## FR/AC ids
DB-0007
## Doc anchors
This file.
## Owner | Model tier | Risk tier
db-dev | T1 | High
## Depends on | Branch
T-037 | feat/T-038-news-macro
## Files allowed to touch
migrations/versions/20261217_0007_news_macro.py, tests/db/test_news_macro.py
## Already exist — do not create again
`news.sources`, `news.articles`, `macro.economic_events`, `macro.economic_releases`, `macro.release_revisions`, `macro.cot_reports`, `macro.cot_positions`, `macro.yields`
## Acceptance criteria
- Branch `feat/T-038-news-macro` from `feat/T-037-analysis`. `down_revision` is `20261217_0006`. Do not edit earlier migrations.
- One new migration file. Text plus CHECK. No PostgreSQL ENUM. Instants are `timestamptz`. Prices are `numeric(18, 5)`.
- No `macro.fed_chunks`. No embedding column. No full article body.
- `macro.calendar_changes` is append-only: REVOKE UPDATE, DELETE.
- Do not invent the 12 impact questions or a news score weight. Open a new PR. Do not merge. Do not migrate the VPS.

### news.clusters
`id bigint` identity PK. `first_article_id bigint` references `news.articles` ON DELETE RESTRICT. `first_published_at timestamptz`. `topic text`. `article_count integer`. `verification text` CHECK `VERIFIED`, `SINGLE_SOURCE`, `UNVERIFIED`. `created_at timestamptz`. Index `(first_published_at DESC)`.

### news.impacts
`id bigint` identity PK. `cluster_id bigint` references `news.clusters` ON DELETE RESTRICT. `impact_level text` CHECK `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`. `usd_effect text` CHECK `UP`, `DOWN`, `NEUTRAL`, `UNKNOWN`. `gold_bullish_reason text`. `gold_bearish_reason text`. `gold_neutral_reason text`. `duration text` CHECK `TRANSIENT`, `LASTING`, `UNKNOWN`. `priced_in text` CHECK `LIKELY`, `UNLIKELY`, `UNKNOWN`. `answers jsonb`. `half_life_hours numeric(8, 2)`. `model_run_id uuid` NULL references `ai.model_runs` ON DELETE RESTRICT. `schema_version text`. `created_at timestamptz`. Unique `(cluster_id, model_run_id)`. Index `(impact_level, created_at DESC)`.

### news.reactions
`id bigint` identity PK. `cluster_id bigint` references `news.clusters` ON DELETE RESTRICT. `asset text`. `minutes_after smallint` CHECK `5`, `15`, `60`. `change numeric(18, 5)`. `computed_at timestamptz`. Unique `(cluster_id, asset, minutes_after)`. No CHECK list on `asset`.

### macro.calendar_changes
`id bigint` identity PK. `event_id bigint` references `macro.economic_events` ON DELETE RESTRICT. `field text`. `old_value text`. `new_value text`. `changed_at timestamptz`. Index `(event_id)`.

### macro.release_reactions
`id bigint` identity PK. `release_id bigint` references `macro.economic_releases` ON DELETE RESTRICT. `asset text` CHECK `XAUUSD`, `DXY`, `US2Y`, `US10Y`. `minutes_after smallint` CHECK `5`, `15`, `60`. `price_before numeric(18, 5)`. `price_after numeric(18, 5)`. `change numeric(18, 5)`. `computed_at timestamptz`. Unique `(release_id, asset, minutes_after)`.

### macro.fed_documents
`id bigint` identity PK. `doc_type text` CHECK `STATEMENT`, `MINUTES`, `PROJECTION`, `SPEECH`, `TESTIMONY`. `title text`. `speaker_role text`. `speaker_name text`. `meeting_date date`. `published_at timestamptz`. `source_url text`. `content_hash text` UNIQUE. `text_ref text`. No CHECK list on `speaker_role`. Do not put a person's name in a CHECK.

### macro.fed_tone
`id bigint` identity PK. `document_id bigint` references `macro.fed_documents` ON DELETE RESTRICT. `previous_document_id bigint` NULL references `macro.fed_documents` ON DELETE RESTRICT. `tone text` CHECK `HAWKISH`, `DOVISH`, `NEUTRAL`. `diff_summary jsonb`. `model_run_id uuid` NULL references `ai.model_runs` ON DELETE RESTRICT. Unique `(document_id)`.

### macro.dollar_data
PK `obs_date date`. `strength_score double precision`. `momentum_5d double precision`. `momentum_20d double precision`. `corr_gold_20d double precision`. `corr_gold_60d double precision`. `stability_flag boolean`.

### macro.gold_futures
`id bigint` identity PK. `contract text`. `expiry_date date`. `snapshot_time timestamptz`. `price numeric(18, 5)`. `volume numeric(18, 2)`. `open_interest numeric(18, 2)`. `"precision" text` CHECK `EXACT`, `APPROXIMATE`. `source text`. `data_status text` CHECK `LIVE`, `DELAYED`, `STALE`, `MISSING`, `VERIFIED`. Unique `(contract, snapshot_time, source)`.
## Out of scope
Collectors, embeddings, COT category math, editing earlier migrations, VPS migrate
## Stop-and-ask triggers
A column above is missing a type you cannot take from this file, or two failed attempts. Do not stop because `docs/` has no section 6 or 7.
