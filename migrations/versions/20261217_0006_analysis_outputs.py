"""Analysis outputs: technical, factors, fundamental, regimes, quant, sessions, lenses.

Revision ID: 20261217_0006
Revises: 20261217_0005
Create Date: 2026-12-17
"""

from collections.abc import Sequence

from alembic import op  # type: ignore[import-not-found]

revision: str = "20261217_0006"
down_revision: str | None = "20261217_0005"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_UPGRADE_SQL = """
CREATE TABLE analysis.technical (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    snapshot_id uuid NOT NULL REFERENCES analysis.snapshots (id) ON DELETE RESTRICT,
    symbol_id bigint NOT NULL REFERENCES market.symbols (id) ON DELETE RESTRICT,
    timeframe text NOT NULL,
    last_candle_time timestamptz,
    trend_state text,
    bias text NOT NULL,
    swing_points jsonb,
    levels jsonb,
    structure_events jsonb,
    patterns jsonb,
    atr double precision,
    momentum double precision,
    volatility_regime text,
    engine_version text,
    UNIQUE (snapshot_id, symbol_id, timeframe),
    CONSTRAINT technical_bias_check
        CHECK (bias IN ('STRONG_BULLISH', 'BULLISH', 'NEUTRAL', 'BEARISH', 'STRONG_BEARISH'))
);

CREATE TABLE analysis.factor_states (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    snapshot_id uuid NOT NULL REFERENCES analysis.snapshots (id) ON DELETE RESTRICT,
    factor_code text NOT NULL,
    current_value double precision,
    trend_5d double precision,
    trend_20d double precision,
    bullish_evidence jsonb,
    bearish_evidence jsonb,
    status text NOT NULL,
    UNIQUE (snapshot_id, factor_code),
    CONSTRAINT factor_states_status_check
        CHECK (status IN ('LIVE', 'DELAYED', 'STALE', 'MISSING', 'VERIFIED'))
);

CREATE TABLE analysis.fundamental (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    snapshot_id uuid NOT NULL REFERENCES analysis.snapshots (id) ON DELETE RESTRICT,
    bias text NOT NULL,
    supporting jsonb,
    opposing jsonb,
    persistence_cycles integer,
    engine_version text,
    UNIQUE (snapshot_id),
    CONSTRAINT fundamental_bias_check
        CHECK (bias IN ('STRONG_BULLISH', 'BULLISH', 'NEUTRAL', 'BEARISH', 'STRONG_BEARISH'))
);

CREATE TABLE analysis.regimes (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    snapshot_id uuid NOT NULL REFERENCES analysis.snapshots (id) ON DELETE RESTRICT,
    regime_label text,
    inflation_state text,
    growth_state text,
    policy_stance text,
    cycle_phase text,
    confidence numeric(7, 4),
    started_at timestamptz,
    previous_regime_id bigint NULL REFERENCES analysis.regimes (id) ON DELETE RESTRICT,
    gold_behavior jsonb,
    UNIQUE (snapshot_id)
);

CREATE INDEX regimes_started_at_idx ON analysis.regimes (started_at);

CREATE TABLE analysis.quant_models (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name text NOT NULL,
    version text NOT NULL,
    method text,
    input_spec jsonb,
    historical_accuracy jsonb,
    limitations text,
    created_at timestamptz,
    UNIQUE (name, version)
);

CREATE TABLE analysis.quant_results (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    snapshot_id uuid NOT NULL REFERENCES analysis.snapshots (id) ON DELETE RESTRICT,
    model_id bigint NOT NULL REFERENCES analysis.quant_models (id) ON DELETE RESTRICT,
    output jsonb,
    sample_size integer,
    low_sample boolean,
    UNIQUE (snapshot_id, model_id)
);

CREATE TABLE analysis.session_stats (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    snapshot_id uuid NOT NULL REFERENCES analysis.snapshots (id) ON DELETE RESTRICT,
    session_name text NOT NULL,
    high numeric(18, 5),
    low numeric(18, 5),
    range_to_atr double precision,
    avg_spread numeric(18, 5),
    volume_proxy double precision,
    UNIQUE (snapshot_id, session_name),
    CONSTRAINT session_stats_session_name_check
        CHECK (session_name IN ('ASIA', 'LONDON', 'NEW_YORK', 'OVERLAP'))
);

CREATE TABLE analysis.lens_results (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    snapshot_id uuid NOT NULL REFERENCES analysis.snapshots (id) ON DELETE RESTRICT,
    lens text NOT NULL,
    verdict text NOT NULL,
    evidence jsonb,
    model_run_id uuid NULL REFERENCES ai.model_runs (id) ON DELETE RESTRICT,
    UNIQUE (snapshot_id, lens),
    CONSTRAINT lens_results_verdict_check
        CHECK (verdict IN ('SUPPORTS_BUY', 'SUPPORTS_SELL', 'NEUTRAL', 'INSUFFICIENT_DATA'))
);

REVOKE UPDATE, DELETE ON TABLE analysis.technical FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE analysis.factor_states FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE analysis.fundamental FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE analysis.regimes FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE analysis.quant_models FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE analysis.quant_results FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE analysis.session_stats FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE analysis.lens_results FROM PUBLIC;
"""

_DOWNGRADE_SQL = """
DROP TABLE IF EXISTS analysis.quant_results;
DROP TABLE IF EXISTS analysis.lens_results;
DROP TABLE IF EXISTS analysis.technical;
DROP TABLE IF EXISTS analysis.factor_states;
DROP TABLE IF EXISTS analysis.fundamental;
DROP TABLE IF EXISTS analysis.session_stats;
DROP TABLE IF EXISTS analysis.regimes;
DROP TABLE IF EXISTS analysis.quant_models;
"""


def upgrade() -> None:
    op.execute(_UPGRADE_SQL)


def downgrade() -> None:
    op.execute(_DOWNGRADE_SQL)
