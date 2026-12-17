"""News clusters and macro extras: calendar, Fed, dollar, gold futures.

Revision ID: 20261217_0007
Revises: 20261217_0006
Create Date: 2026-12-17
"""

from collections.abc import Sequence

from alembic import op  # type: ignore[import-not-found]

revision: str = "20261217_0007"
down_revision: str | None = "20261217_0006"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_UPGRADE_SQL = """
CREATE TABLE news.clusters (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    first_article_id bigint NOT NULL REFERENCES news.articles (id) ON DELETE RESTRICT,
    first_published_at timestamptz,
    topic text,
    article_count integer,
    verification text NOT NULL,
    created_at timestamptz,
    CONSTRAINT clusters_verification_check
        CHECK (verification IN ('VERIFIED', 'SINGLE_SOURCE', 'UNVERIFIED'))
);

CREATE INDEX clusters_first_published_at_idx
    ON news.clusters (first_published_at DESC);

CREATE TABLE news.impacts (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cluster_id bigint NOT NULL REFERENCES news.clusters (id) ON DELETE RESTRICT,
    impact_level text NOT NULL,
    usd_effect text NOT NULL,
    gold_bullish_reason text,
    gold_bearish_reason text,
    gold_neutral_reason text,
    duration text NOT NULL,
    priced_in text NOT NULL,
    answers jsonb,
    half_life_hours numeric(8, 2),
    model_run_id uuid NULL REFERENCES ai.model_runs (id) ON DELETE RESTRICT,
    schema_version text,
    created_at timestamptz,
    UNIQUE (cluster_id, model_run_id),
    CONSTRAINT impacts_impact_level_check
        CHECK (impact_level IN ('CRITICAL', 'HIGH', 'MEDIUM', 'LOW')),
    CONSTRAINT impacts_usd_effect_check
        CHECK (usd_effect IN ('UP', 'DOWN', 'NEUTRAL', 'UNKNOWN')),
    CONSTRAINT impacts_duration_check
        CHECK (duration IN ('TRANSIENT', 'LASTING', 'UNKNOWN')),
    CONSTRAINT impacts_priced_in_check
        CHECK (priced_in IN ('LIKELY', 'UNLIKELY', 'UNKNOWN'))
);

CREATE INDEX impacts_impact_level_created_at_idx
    ON news.impacts (impact_level, created_at DESC);

CREATE TABLE news.reactions (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cluster_id bigint NOT NULL REFERENCES news.clusters (id) ON DELETE RESTRICT,
    asset text NOT NULL,
    minutes_after smallint NOT NULL,
    change numeric(18, 5),
    computed_at timestamptz,
    UNIQUE (cluster_id, asset, minutes_after),
    CONSTRAINT reactions_minutes_after_check
        CHECK (minutes_after IN (5, 15, 60))
);

CREATE TABLE macro.calendar_changes (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    event_id bigint NOT NULL REFERENCES macro.economic_events (id) ON DELETE RESTRICT,
    field text,
    old_value text,
    new_value text,
    changed_at timestamptz
);

CREATE INDEX calendar_changes_event_id_idx ON macro.calendar_changes (event_id);

CREATE TABLE macro.release_reactions (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    release_id bigint NOT NULL REFERENCES macro.economic_releases (id) ON DELETE RESTRICT,
    asset text NOT NULL,
    minutes_after smallint NOT NULL,
    price_before numeric(18, 5),
    price_after numeric(18, 5),
    change numeric(18, 5),
    computed_at timestamptz,
    UNIQUE (release_id, asset, minutes_after),
    CONSTRAINT release_reactions_asset_check
        CHECK (asset IN ('XAUUSD', 'DXY', 'US2Y', 'US10Y')),
    CONSTRAINT release_reactions_minutes_after_check
        CHECK (minutes_after IN (5, 15, 60))
);

CREATE TABLE macro.fed_documents (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    doc_type text NOT NULL,
    title text,
    speaker_role text,
    speaker_name text,
    meeting_date date,
    published_at timestamptz,
    source_url text,
    content_hash text NOT NULL UNIQUE,
    text_ref text,
    CONSTRAINT fed_documents_doc_type_check
        CHECK (doc_type IN ('STATEMENT', 'MINUTES', 'PROJECTION', 'SPEECH', 'TESTIMONY'))
);

CREATE TABLE macro.fed_tone (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    document_id bigint NOT NULL REFERENCES macro.fed_documents (id) ON DELETE RESTRICT,
    previous_document_id bigint NULL REFERENCES macro.fed_documents (id) ON DELETE RESTRICT,
    tone text NOT NULL,
    diff_summary jsonb,
    model_run_id uuid NULL REFERENCES ai.model_runs (id) ON DELETE RESTRICT,
    UNIQUE (document_id),
    CONSTRAINT fed_tone_tone_check
        CHECK (tone IN ('HAWKISH', 'DOVISH', 'NEUTRAL'))
);

CREATE TABLE macro.dollar_data (
    obs_date date PRIMARY KEY,
    strength_score double precision,
    momentum_5d double precision,
    momentum_20d double precision,
    corr_gold_20d double precision,
    corr_gold_60d double precision,
    stability_flag boolean
);

CREATE TABLE macro.gold_futures (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    contract text NOT NULL,
    expiry_date date,
    snapshot_time timestamptz NOT NULL,
    price numeric(18, 5),
    volume numeric(18, 2),
    open_interest numeric(18, 2),
    "precision" text NOT NULL,
    source text NOT NULL,
    data_status text NOT NULL,
    UNIQUE (contract, snapshot_time, source),
    CONSTRAINT gold_futures_precision_check
        CHECK ("precision" IN ('EXACT', 'APPROXIMATE')),
    CONSTRAINT gold_futures_data_status_check
        CHECK (data_status IN ('LIVE', 'DELAYED', 'STALE', 'MISSING', 'VERIFIED'))
);

REVOKE UPDATE, DELETE ON TABLE macro.calendar_changes FROM PUBLIC;
"""

_DOWNGRADE_SQL = """
DROP TABLE IF EXISTS news.impacts;
DROP TABLE IF EXISTS news.reactions;
DROP TABLE IF EXISTS news.clusters;
DROP TABLE IF EXISTS macro.calendar_changes;
DROP TABLE IF EXISTS macro.release_reactions;
DROP TABLE IF EXISTS macro.fed_tone;
DROP TABLE IF EXISTS macro.fed_documents;
DROP TABLE IF EXISTS macro.dollar_data;
DROP TABLE IF EXISTS macro.gold_futures;
"""


def upgrade() -> None:
    op.execute(_UPGRADE_SQL)


def downgrade() -> None:
    op.execute(_DOWNGRADE_SQL)
