"""Signal children: scores, checks, evidence, invalidations, risk, alerts.

Revision ID: 20261217_0005
Revises: 20261217_0004
Create Date: 2026-12-17
"""

from collections.abc import Sequence

from alembic import op  # type: ignore[import-not-found]

revision: str = "20261217_0005"
down_revision: str | None = "20261217_0004"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_UPGRADE_SQL = """
CREATE TABLE signals.score_components (
    signal_id uuid NOT NULL REFERENCES signals.signals (id) ON DELETE RESTRICT,
    module text NOT NULL,
    name text NOT NULL,
    raw_value numeric(10, 4),
    weight numeric(10, 4),
    weighted_points numeric(10, 4),
    cap_applied boolean,
    data_status text NOT NULL,
    PRIMARY KEY (signal_id, module, name),
    CONSTRAINT score_components_module_check
        CHECK (module IN (
            'M1', 'M2', 'M3', 'M4', 'M5', 'M6', 'M7', 'M8', 'M9', 'M10',
            'M11', 'M12', 'M13', 'M14', 'M15', 'M16', 'M17', 'M18', 'M19', 'M20',
            'M21', 'M22', 'M23', 'M24', 'M25', 'M26', 'M27', 'M28', 'M29'
        )),
    CONSTRAINT score_components_data_status_check
        CHECK (data_status IN ('LIVE', 'DELAYED', 'STALE', 'MISSING', 'VERIFIED'))
);

CREATE TABLE signals.green_checks (
    signal_id uuid NOT NULL REFERENCES signals.signals (id) ON DELETE RESTRICT,
    check_no smallint NOT NULL,
    status text NOT NULL,
    detail text,
    data_ref jsonb,
    PRIMARY KEY (signal_id, check_no),
    CONSTRAINT green_checks_check_no_check
        CHECK (check_no BETWEEN 1 AND 11),
    CONSTRAINT green_checks_status_check
        CHECK (status IN ('PASS', 'FAIL', 'PENDING', 'DATA UNAVAILABLE'))
);

CREATE TABLE signals.evidence (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    signal_id uuid NOT NULL REFERENCES signals.signals (id) ON DELETE RESTRICT,
    side text NOT NULL,
    module text,
    "text" text,
    data_ref jsonb,
    CONSTRAINT evidence_side_check
        CHECK (side IN ('SUPPORT', 'OPPOSE'))
);

CREATE INDEX evidence_signal_side_idx ON signals.evidence (signal_id, side);

CREATE TABLE signals.invalidations (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    signal_id uuid NOT NULL REFERENCES signals.signals (id) ON DELETE RESTRICT,
    condition_text text,
    condition_expr jsonb,
    triggered_at timestamptz
);

CREATE INDEX invalidations_signal_idx ON signals.invalidations (signal_id);

CREATE TABLE signals.risk_plans (
    signal_id uuid NOT NULL PRIMARY KEY REFERENCES signals.signals (id) ON DELETE RESTRICT,
    risk_pct numeric(7, 4),
    sl_distance numeric(18, 5),
    lot_formula_version text,
    lot_per_1000_usd numeric(10, 4),
    daily_risk_used_pct numeric(7, 4),
    streak_level integer,
    blocked boolean,
    block_reason text
);

CREATE TABLE signals.alerts (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    signal_id uuid NOT NULL REFERENCES signals.signals (id) ON DELETE RESTRICT,
    channel text NOT NULL,
    kind text,
    sent_at timestamptz,
    delivery_status text,
    message_hash text,
    dedupe_key text UNIQUE,
    CONSTRAINT alerts_channel_check
        CHECK (channel IN ('TELEGRAM', 'DASHBOARD'))
);

REVOKE UPDATE, DELETE ON TABLE signals.score_components FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE signals.green_checks FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE signals.evidence FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE signals.invalidations FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE signals.risk_plans FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE signals.alerts FROM PUBLIC;
"""

_DOWNGRADE_SQL = """
DROP TABLE IF EXISTS signals.alerts;
DROP TABLE IF EXISTS signals.risk_plans;
DROP TABLE IF EXISTS signals.invalidations;
DROP TABLE IF EXISTS signals.evidence;
DROP TABLE IF EXISTS signals.green_checks;
DROP TABLE IF EXISTS signals.score_components;
"""


def upgrade() -> None:
    op.execute(_UPGRADE_SQL)


def downgrade() -> None:
    op.execute(_DOWNGRADE_SQL)
