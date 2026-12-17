"""Ops remainder: users, jobs, logs, budgets, kill switch, audit.

Revision ID: 20261217_0003
Revises: 20261217_0002
Create Date: 2026-12-17
"""

from collections.abc import Sequence

from alembic import op  # type: ignore[import-not-found]

revision: str = "20261217_0003"
down_revision: str | None = "20261217_0002"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_UPGRADE_SQL = """
CREATE TABLE ops.users (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    telegram_chat_id bigint NOT NULL UNIQUE,
    display_name text,
    role text NOT NULL,
    password_hash text,
    timezone text NOT NULL DEFAULT 'Asia/Dhaka',
    language text,
    quiet_hours jsonb,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT users_role_check
        CHECK (role IN ('OWNER', 'OPERATOR', 'VIEWER'))
);

CREATE TABLE ops.job_runs (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cycle_id uuid,
    job_name text NOT NULL,
    stage text,
    scheduled_for timestamptz NOT NULL,
    started_at timestamptz,
    finished_at timestamptz,
    status text NOT NULL,
    error text,
    trace_id text,
    UNIQUE (job_name, scheduled_for),
    CONSTRAINT job_runs_status_check
        CHECK (status IN ('OK', 'LATE', 'FAILED', 'SKIPPED'))
);

CREATE INDEX job_runs_cycle_id_idx ON ops.job_runs (cycle_id);

CREATE TABLE ops.system_logs (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    ts timestamptz NOT NULL DEFAULT now(),
    level text NOT NULL,
    module text NOT NULL,
    cycle_id uuid,
    message text NOT NULL,
    context jsonb
);

CREATE INDEX system_logs_ts_idx ON ops.system_logs (ts);
CREATE INDEX system_logs_cycle_id_idx ON ops.system_logs (cycle_id);

CREATE TABLE ops.notification_logs (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    signal_id uuid NULL REFERENCES signals.signals (id) ON DELETE RESTRICT,
    message_type text NOT NULL,
    dedupe_key text NOT NULL,
    channel text NOT NULL,
    telegram_message_id bigint,
    reply_to_message_id bigint,
    status text NOT NULL,
    attempts integer,
    error text,
    payload_hash text,
    sent_at timestamptz,
    CONSTRAINT notification_logs_status_check
        CHECK (status IN ('QUEUED', 'SENT', 'FAILED'))
);

CREATE UNIQUE INDEX notification_logs_sent_dedupe
    ON ops.notification_logs (channel, dedupe_key)
    WHERE status = 'SENT';

CREATE INDEX notification_logs_signal_id_idx ON ops.notification_logs (signal_id);

CREATE TABLE ops.kill_switch_events (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    action text NOT NULL,
    reason text,
    triggered_by text NOT NULL,
    triggered_at timestamptz NOT NULL,
    cleared_at timestamptz,
    CONSTRAINT kill_switch_events_action_check
        CHECK (action IN ('PAUSE', 'RESUME', 'SAFE_MODE', 'RISK_LOCK', 'COST_CAP'))
);

CREATE INDEX kill_switch_events_triggered_at_idx
    ON ops.kill_switch_events (triggered_at DESC);

CREATE TABLE ops.budgets (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    provider text NOT NULL,
    period_type text NOT NULL,
    period_start date NOT NULL,
    cap_usd numeric(12, 2) NOT NULL,
    spent_usd numeric(12, 2) NOT NULL,
    alert_80_sent boolean NOT NULL DEFAULT false,
    UNIQUE (provider, period_type, period_start),
    CONSTRAINT budgets_period_type_check
        CHECK (period_type IN ('DAY', 'MONTH'))
);

CREATE TABLE ops.audit_log (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    entity text NOT NULL,
    entity_id text NOT NULL,
    action text NOT NULL,
    old_value jsonb,
    new_value jsonb,
    actor text NOT NULL,
    reason text,
    at timestamptz NOT NULL
);

CREATE INDEX audit_log_entity_idx ON ops.audit_log (entity, entity_id);

REVOKE UPDATE, DELETE ON TABLE ops.kill_switch_events FROM PUBLIC;
REVOKE UPDATE, DELETE ON TABLE ops.audit_log FROM PUBLIC;
"""

_DOWNGRADE_SQL = """
DROP TABLE IF EXISTS ops.audit_log;
DROP TABLE IF EXISTS ops.budgets;
DROP TABLE IF EXISTS ops.kill_switch_events;
DROP TABLE IF EXISTS ops.notification_logs;
DROP TABLE IF EXISTS ops.system_logs;
DROP TABLE IF EXISTS ops.job_runs;
DROP TABLE IF EXISTS ops.users;
"""


def upgrade() -> None:
    op.execute(_UPGRADE_SQL)


def downgrade() -> None:
    op.execute(_DOWNGRADE_SQL)
