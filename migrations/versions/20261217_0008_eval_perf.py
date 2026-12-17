"""Eval sets, consensus, screenshots, and perf tables.

Revision ID: 20261217_0008
Revises: 20261217_0007
Create Date: 2026-12-17
"""

from collections.abc import Sequence

from alembic import op  # type: ignore[import-not-found]

revision: str = "20261217_0008"
down_revision: str | None = "20261217_0007"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_UPGRADE_SQL = """
CREATE TABLE ai.consensus (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    snapshot_id uuid NOT NULL REFERENCES analysis.snapshots (id) ON DELETE RESTRICT,
    rule_version text NOT NULL,
    votes jsonb,
    result text NOT NULL,
    agree_count integer,
    available_count integer,
    veto boolean,
    UNIQUE (snapshot_id, rule_version),
    CONSTRAINT consensus_result_check
        CHECK (result IN ('BUY', 'SELL', 'NO TRADE'))
);

CREATE TABLE ai.eval_sets (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    name text NOT NULL,
    version text NOT NULL,
    UNIQUE (name, version)
);

CREATE TABLE ai.eval_cases (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    set_id uuid NOT NULL REFERENCES ai.eval_sets (id) ON DELETE RESTRICT,
    case_key text NOT NULL,
    input_payload jsonb,
    expected jsonb,
    labeled_by text,
    UNIQUE (set_id, case_key)
);

CREATE TABLE ai.eval_runs (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    set_id uuid NOT NULL REFERENCES ai.eval_sets (id) ON DELETE RESTRICT,
    model_id uuid NOT NULL REFERENCES ai.model_registry (id) ON DELETE RESTRICT,
    prompt_set_id uuid NOT NULL REFERENCES ai.prompt_sets (id) ON DELETE RESTRICT,
    metrics jsonb
);

CREATE TABLE ai.eval_results (
    run_id uuid NOT NULL REFERENCES ai.eval_runs (id) ON DELETE RESTRICT,
    case_id uuid NOT NULL REFERENCES ai.eval_cases (id) ON DELETE RESTRICT,
    answer jsonb,
    passed boolean,
    note text,
    PRIMARY KEY (run_id, case_id)
);

CREATE TABLE journal.screenshots (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    trade_id bigint NOT NULL REFERENCES journal.trades (id) ON DELETE RESTRICT,
    file_ref text,
    taken_at timestamptz
);

CREATE TABLE perf.daily_metrics (
    date date PRIMARY KEY,
    signals_count integer,
    win_rate numeric(7, 4),
    avg_r numeric(10, 4),
    expectancy numeric(10, 4),
    max_dd_r numeric(10, 4),
    no_trade_days integer
);

CREATE TABLE perf.score_bucket_stats (
    rule_version text NOT NULL,
    bucket text NOT NULL,
    n integer,
    win_rate numeric(7, 4),
    avg_r numeric(10, 4),
    ci_low numeric(10, 4),
    ci_high numeric(10, 4),
    label text,
    PRIMARY KEY (rule_version, bucket),
    CONSTRAINT score_bucket_stats_bucket_check
        CHECK (bucket IN ('0-59', '60-69', '70-79', '80-89', '90-100'))
);

CREATE TABLE perf.model_scorecard (
    model_id uuid NOT NULL REFERENCES ai.model_registry (id) ON DELETE RESTRICT,
    period text NOT NULL,
    valid_rate numeric(7, 4),
    number_error_rate numeric(7, 4),
    direction_agree_rate numeric(7, 4),
    cost_usd numeric(12, 2),
    veto_useful_rate numeric(7, 4),
    PRIMARY KEY (model_id, period)
);

CREATE TABLE perf.postmortems (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    signal_id uuid NOT NULL REFERENCES signals.signals (id) ON DELETE RESTRICT,
    reason_code text,
    lesson text,
    rule_change_proposed text,
    created_by text
);
"""

_DOWNGRADE_SQL = """
DROP TABLE IF EXISTS ai.eval_results;
DROP TABLE IF EXISTS ai.eval_runs;
DROP TABLE IF EXISTS ai.eval_cases;
DROP TABLE IF EXISTS ai.eval_sets;
DROP TABLE IF EXISTS ai.consensus;
DROP TABLE IF EXISTS journal.screenshots;
DROP TABLE IF EXISTS perf.daily_metrics;
DROP TABLE IF EXISTS perf.score_bucket_stats;
DROP TABLE IF EXISTS perf.model_scorecard;
DROP TABLE IF EXISTS perf.postmortems;
"""


def upgrade() -> None:
    op.execute(_UPGRADE_SQL)


def downgrade() -> None:
    op.execute(_DOWNGRADE_SQL)
