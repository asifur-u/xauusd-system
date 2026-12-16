"""Core schemas from the database design. Text plus CHECK, no ENUM types.

Revision ID: 20261217_0002
Revises: 20261216_0001
Create Date: 2026-12-17
"""

from collections.abc import Sequence

from alembic import op  # type: ignore[import-not-found]

revision: str = "20261217_0002"
down_revision: str | None = "20261216_0001"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_UPGRADE_SQL = """
CREATE SCHEMA IF NOT EXISTS market;
CREATE SCHEMA IF NOT EXISTS macro;
CREATE SCHEMA IF NOT EXISTS news;
CREATE SCHEMA IF NOT EXISTS analysis;
CREATE SCHEMA IF NOT EXISTS ai;
CREATE SCHEMA IF NOT EXISTS signals;
CREATE SCHEMA IF NOT EXISTS journal;
CREATE SCHEMA IF NOT EXISTS perf;

CREATE TABLE ops.config_versions (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    version text NOT NULL UNIQUE,
    content jsonb NOT NULL,
    content_hash char(64) NOT NULL UNIQUE,
    change_reason text,
    created_by uuid,
    created_at timestamptz NOT NULL DEFAULT now(),
    activated_at timestamptz,
    deactivated_at timestamptz,
    is_active boolean NOT NULL DEFAULT false
);

CREATE UNIQUE INDEX config_versions_one_active
    ON ops.config_versions (is_active)
    WHERE is_active;

CREATE TABLE ops.strategy_versions (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    version text NOT NULL UNIQUE,
    git_sha text,
    description text,
    backtest_report_ref text,
    oos_report_ref text,
    status text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now(),
    promoted_at timestamptz,
    promoted_by uuid,
    CONSTRAINT strategy_versions_status_check
        CHECK (status IN ('DRAFT', 'STAGING', 'PRODUCTION', 'RETIRED'))
);

CREATE UNIQUE INDEX strategy_versions_one_production
    ON ops.strategy_versions (status)
    WHERE status = 'PRODUCTION';

CREATE TABLE market.symbols (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    symbol text NOT NULL UNIQUE,
    broker_symbol text,
    asset_class text,
    base_currency text,
    quote_currency text,
    is_active boolean NOT NULL DEFAULT true
);

CREATE TABLE market.candles (
    symbol_id bigint NOT NULL REFERENCES market.symbols (id) ON DELETE RESTRICT,
    timeframe text NOT NULL,
    open_time timestamptz NOT NULL,
    source text NOT NULL,
    open numeric(18, 5) NOT NULL,
    high numeric(18, 5) NOT NULL,
    low numeric(18, 5) NOT NULL,
    close numeric(18, 5) NOT NULL,
    tick_volume numeric(18, 2),
    real_volume numeric(18, 2),
    spread_avg numeric(18, 5),
    data_status text NOT NULL,
    fetched_at timestamptz NOT NULL,
    known_at timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY (symbol_id, timeframe, open_time, source),
    CONSTRAINT candles_data_status_check
        CHECK (data_status IN ('LIVE', 'DELAYED', 'STALE', 'MISSING', 'VERIFIED')),
    CONSTRAINT candles_range_check
        CHECK (
            high >= GREATEST(open, close, low)
            AND low <= LEAST(open, close, high)
        )
);

CREATE TABLE macro.series_catalog (
    series_id text PRIMARY KEY,
    name text NOT NULL,
    unit text,
    frequency text,
    source text NOT NULL,
    is_critical boolean NOT NULL DEFAULT false
);

CREATE TABLE macro.yields (
    series_id text NOT NULL REFERENCES macro.series_catalog (series_id) ON DELETE RESTRICT,
    obs_date date NOT NULL,
    value numeric(8, 4) NOT NULL,
    source text NOT NULL,
    data_status text NOT NULL,
    known_at timestamptz NOT NULL,
    PRIMARY KEY (series_id, obs_date),
    CONSTRAINT yields_data_status_check
        CHECK (data_status IN ('LIVE', 'DELAYED', 'STALE', 'MISSING', 'VERIFIED'))
);

CREATE TABLE macro.economic_events (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    source text NOT NULL,
    event_key text NOT NULL,
    name text NOT NULL,
    indicator_code text,
    country text,
    currency text,
    impact_level text NOT NULL,
    scheduled_at timestamptz NOT NULL,
    period_label text,
    source_url text,
    UNIQUE (source, event_key),
    CONSTRAINT economic_events_impact_check
        CHECK (impact_level IN ('CRITICAL', 'HIGH', 'MEDIUM', 'LOW'))
);

CREATE TABLE macro.economic_releases (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    event_id bigint NOT NULL UNIQUE
        REFERENCES macro.economic_events (id) ON DELETE RESTRICT,
    status text NOT NULL,
    unit text,
    released_at timestamptz,
    known_at timestamptz NOT NULL,
    verification text NOT NULL,
    verified_at timestamptz,
    official_url text,
    surprise numeric(18, 5),
    surprise_z double precision,
    CONSTRAINT economic_releases_status_check
        CHECK (status IN ('SCHEDULED', 'RELEASED', 'REVISED')),
    CONSTRAINT economic_releases_verification_check
        CHECK (verification IN ('VERIFIED', 'SINGLE_SOURCE', 'UNVERIFIED'))
);

CREATE TABLE macro.release_revisions (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    release_id bigint NOT NULL
        REFERENCES macro.economic_releases (id) ON DELETE RESTRICT,
    field text NOT NULL,
    value numeric(18, 5),
    revision_no integer NOT NULL,
    source text NOT NULL,
    known_at timestamptz NOT NULL,
    UNIQUE (release_id, field, revision_no),
    CONSTRAINT release_revisions_field_check
        CHECK (field IN ('FORECAST', 'PREVIOUS', 'ACTUAL'))
);

CREATE TABLE macro.cot_reports (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    market_code text NOT NULL,
    report_type text NOT NULL,
    as_of_date date NOT NULL,
    release_date date,
    open_interest numeric(18, 2),
    source_url text,
    fetched_at timestamptz NOT NULL,
    UNIQUE (market_code, report_type, as_of_date),
    CONSTRAINT cot_reports_type_check
        CHECK (report_type IN ('DISAGGREGATED', 'LEGACY'))
);

CREATE TABLE macro.cot_positions (
    report_id bigint NOT NULL
        REFERENCES macro.cot_reports (id) ON DELETE RESTRICT,
    trader_category text NOT NULL,
    long_contracts numeric(18, 2),
    short_contracts numeric(18, 2),
    spread_contracts numeric(18, 2),
    net_contracts numeric(18, 2),
    weekly_change_net numeric(18, 2),
    percentile_3y numeric(7, 4),
    percentile_5y numeric(7, 4),
    PRIMARY KEY (report_id, trader_category)
);

CREATE TABLE news.sources (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name text NOT NULL,
    domain text NOT NULL UNIQUE,
    source_type text NOT NULL,
    reliability_tier integer NOT NULL,
    licence_status text NOT NULL,
    may_store_text boolean NOT NULL DEFAULT false,
    is_active boolean NOT NULL DEFAULT true,
    CONSTRAINT news_sources_type_check
        CHECK (source_type IN ('OFFICIAL', 'WIRE', 'RSS', 'CALENDAR_API')),
    CONSTRAINT news_sources_licence_check
        CHECK (licence_status IN ('OK', 'CHECK', 'RESTRICTED')),
    CONSTRAINT news_sources_tier_check
        CHECK (reliability_tier BETWEEN 1 AND 3)
);

CREATE TABLE news.articles (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    source_id bigint NOT NULL REFERENCES news.sources (id) ON DELETE RESTRICT,
    external_id text NOT NULL,
    url text NOT NULL,
    url_hash char(64) NOT NULL UNIQUE,
    headline text NOT NULL,
    publisher text,
    published_at timestamptz,
    fetched_at timestamptz NOT NULL,
    language text,
    summary text,
    verification text NOT NULL,
    content_hash char(64),
    UNIQUE (source_id, external_id),
    CONSTRAINT news_articles_verification_check
        CHECK (verification IN ('VERIFIED', 'SINGLE_SOURCE', 'UNVERIFIED'))
);

CREATE TABLE analysis.snapshots (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    cycle_id uuid NOT NULL UNIQUE,
    as_of timestamptz NOT NULL,
    input_refs jsonb NOT NULL,
    payload jsonb NOT NULL,
    payload_hash char(64) NOT NULL UNIQUE,
    data_quality jsonb NOT NULL,
    schema_version text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE ai.model_registry (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    provider text NOT NULL,
    model_name text NOT NULL,
    role text NOT NULL,
    is_enabled boolean NOT NULL DEFAULT true,
    input_price_per_mtok numeric(12, 6),
    output_price_per_mtok numeric(12, 6),
    valid_from timestamptz NOT NULL,
    UNIQUE (provider, model_name, valid_from),
    CONSTRAINT model_registry_provider_check
        CHECK (provider IN ('OPENAI', 'ANTHROPIC', 'DEEPSEEK', 'GOOGLE')),
    CONSTRAINT model_registry_role_check
        CHECK (role IN ('TRIAGE', 'SYNTHESIS', 'REPORT'))
);

CREATE TABLE ai.prompts (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    name text NOT NULL,
    version text NOT NULL,
    role text NOT NULL,
    template_hash char(64) NOT NULL,
    template_ref text NOT NULL,
    schema_version text NOT NULL,
    status text NOT NULL,
    UNIQUE (name, version)
);

CREATE TABLE ai.prompt_sets (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    version text NOT NULL UNIQUE,
    prompt_ids uuid[] NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now(),
    status text NOT NULL
);

CREATE TABLE ai.model_runs (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    snapshot_id uuid NOT NULL REFERENCES analysis.snapshots (id) ON DELETE RESTRICT,
    model_id uuid NOT NULL REFERENCES ai.model_registry (id) ON DELETE RESTRICT,
    prompt_set_id uuid NOT NULL REFERENCES ai.prompt_sets (id) ON DELETE RESTRICT,
    task text NOT NULL,
    request_hash char(64) NOT NULL,
    status text NOT NULL,
    started_at timestamptz NOT NULL,
    finished_at timestamptz,
    latency_ms integer,
    input_tokens integer,
    output_tokens integer,
    cost_usd numeric(10, 6),
    answer jsonb,
    schema_valid boolean NOT NULL,
    rejected_claims jsonb,
    error text,
    CONSTRAINT model_runs_status_check
        CHECK (status IN ('OK', 'INVALID_SCHEMA', 'TIMEOUT', 'ERROR', 'REJECTED')),
    CONSTRAINT model_runs_task_check
        CHECK (task IN ('NEWS_TRIAGE', 'FUNDAMENTAL', 'SIGNAL_OPINION', 'REPORT_TEXT'))
);

CREATE TABLE signals.signals (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    created_at timestamptz NOT NULL DEFAULT now(),
    symbol text NOT NULL DEFAULT 'XAUUSD',
    direction text NOT NULL,
    state text NOT NULL DEFAULT 'NEW',
    score smallint NOT NULL,
    category text,
    entry_low numeric(12, 3),
    entry_high numeric(12, 3),
    sl numeric(12, 3),
    tp1 numeric(12, 3),
    tp2 numeric(12, 3),
    tp3 numeric(12, 3),
    rr_min numeric(6, 2),
    snapshot_id uuid NOT NULL REFERENCES analysis.snapshots (id) ON DELETE RESTRICT,
    config_version_id uuid NOT NULL
        REFERENCES ops.config_versions (id) ON DELETE RESTRICT,
    strategy_version_id uuid NOT NULL
        REFERENCES ops.strategy_versions (id) ON DELETE RESTRICT,
    prompt_set_id uuid NOT NULL REFERENCES ai.prompt_sets (id) ON DELETE RESTRICT,
    expires_at timestamptz,
    source text NOT NULL,
    historical_win_prob_status text NOT NULL DEFAULT 'NOT VALIDATED',
    supersedes_id uuid REFERENCES signals.signals (id) ON DELETE RESTRICT,
    CONSTRAINT signals_score_check CHECK (score BETWEEN 0 AND 100),
    CONSTRAINT signals_direction_check
        CHECK (direction IN ('BUY', 'SELL', 'NO TRADE')),
    CONSTRAINT signals_state_check
        CHECK (state IN (
            'NEW', 'WAITING', 'ACTIVE', 'COMPLETED', 'EXPIRED', 'CANCELLED', 'BLOCKED'
        )),
    CONSTRAINT signals_category_check
        CHECK (category IS NULL OR category IN (
            'NO TRADE', 'NORMAL', 'GOOD', 'GREAT', 'STRONG',
            'SUPER STRONG', 'PERFECT', 'BLOCKED'
        )),
    CONSTRAINT signals_source_check
        CHECK (source IN ('HOURLY', 'WATCHER', 'MANUAL_RERUN')),
    CONSTRAINT signals_sl_when_trading
        CHECK (direction = 'NO TRADE' OR sl IS NOT NULL),
    CONSTRAINT signals_buy_sl_below
        CHECK (direction <> 'BUY' OR sl < entry_low),
    CONSTRAINT signals_sell_sl_above
        CHECK (direction <> 'SELL' OR sl > entry_high)
);

CREATE TABLE signals.signal_events (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    signal_id uuid NOT NULL REFERENCES signals.signals (id) ON DELETE RESTRICT,
    at timestamptz NOT NULL,
    from_state text,
    to_state text NOT NULL,
    reason text,
    actor text NOT NULL,
    payload jsonb,
    CONSTRAINT signal_events_actor_check CHECK (actor IN ('SYSTEM', 'USER')),
    CONSTRAINT signal_events_to_state_check
        CHECK (to_state IN (
            'NEW', 'WAITING', 'ACTIVE', 'COMPLETED', 'EXPIRED', 'CANCELLED', 'BLOCKED'
        ))
);

CREATE TABLE signals.outcomes (
    signal_id uuid PRIMARY KEY REFERENCES signals.signals (id) ON DELETE RESTRICT,
    result text NOT NULL,
    entry_touched_at timestamptz,
    exit_at timestamptz,
    mfe numeric(12, 3),
    mae numeric(12, 3),
    r_multiple numeric(8, 4),
    measured_by_rule_version text NOT NULL,
    CONSTRAINT outcomes_result_check
        CHECK (result IN (
            'TP1', 'TP2', 'TP3', 'SL', 'EXPIRED', 'CANCELLED', 'MANUAL_CLOSE'
        ))
);

CREATE TABLE journal.trades (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    signal_id uuid REFERENCES signals.signals (id) ON DELETE RESTRICT,
    opened_at timestamptz NOT NULL,
    closed_at timestamptz,
    direction text NOT NULL,
    entry numeric(12, 3),
    exit numeric(12, 3),
    sl numeric(12, 3),
    tp numeric(12, 3),
    lot numeric(10, 2),
    pnl_usd numeric(18, 2),
    followed_signal boolean,
    broker_ticket text,
    note text,
    CONSTRAINT journal_trades_direction_check
        CHECK (direction IN ('BUY', 'SELL', 'NO TRADE'))
);

CREATE TABLE perf.paper_runs (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    strategy_version_id uuid NOT NULL
        REFERENCES ops.strategy_versions (id) ON DELETE RESTRICT,
    start_date date NOT NULL,
    end_date date,
    status text NOT NULL,
    summary jsonb
);

REVOKE UPDATE, DELETE ON TABLE macro.release_revisions FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE ai.model_runs FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE signals.signal_events FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE signals.outcomes FROM PUBLIC;
"""

_DOWNGRADE_SQL = """
DROP TABLE IF EXISTS perf.paper_runs;
DROP TABLE IF EXISTS journal.trades;
DROP TABLE IF EXISTS signals.outcomes;
DROP TABLE IF EXISTS signals.signal_events;
DROP TABLE IF EXISTS signals.signals;
DROP TABLE IF EXISTS ai.model_runs;
DROP TABLE IF EXISTS ai.prompt_sets;
DROP TABLE IF EXISTS ai.prompts;
DROP TABLE IF EXISTS ai.model_registry;
DROP TABLE IF EXISTS analysis.snapshots;
DROP TABLE IF EXISTS news.articles;
DROP TABLE IF EXISTS news.sources;
DROP TABLE IF EXISTS macro.cot_positions;
DROP TABLE IF EXISTS macro.cot_reports;
DROP TABLE IF EXISTS macro.release_revisions;
DROP TABLE IF EXISTS macro.economic_releases;
DROP TABLE IF EXISTS macro.economic_events;
DROP TABLE IF EXISTS macro.yields;
DROP TABLE IF EXISTS macro.series_catalog;
DROP TABLE IF EXISTS market.candles;
DROP TABLE IF EXISTS market.symbols;
DROP TABLE IF EXISTS ops.strategy_versions;
DROP TABLE IF EXISTS ops.config_versions;
"""


def upgrade() -> None:
    op.execute(_UPGRADE_SQL)


def downgrade() -> None:
    op.execute(_DOWNGRADE_SQL)
