"""Append-only ops.data_status_log (FR-M27-02).

Revision ID: 20261216_0001
Revises:
Create Date: 2026-12-16
"""

from collections.abc import Sequence

from alembic import op  # type: ignore[import-not-found]

revision: str = "20261216_0001"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_UPGRADE_SQL = """
CREATE SCHEMA IF NOT EXISTS ops;

CREATE TABLE ops.data_status_log (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    feed_name text NOT NULL,
    status text NOT NULL,
    previous_status text,
    last_data_time timestamptz,
    age_seconds integer,
    detail text,
    observed_at timestamptz NOT NULL,
    CONSTRAINT data_status_log_status_check
        CHECK (status IN ('LIVE', 'DELAYED', 'STALE', 'MISSING', 'VERIFIED')),
    CONSTRAINT data_status_log_previous_status_check
        CHECK (
            previous_status IS NULL
            OR previous_status IN ('LIVE', 'DELAYED', 'STALE', 'MISSING', 'VERIFIED')
        )
);

REVOKE UPDATE, DELETE ON TABLE ops.data_status_log FROM PUBLIC;

DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'xauusd_app') THEN
        EXECUTE 'REVOKE UPDATE, DELETE ON TABLE ops.data_status_log FROM xauusd_app';
        EXECUTE 'GRANT SELECT, INSERT ON TABLE ops.data_status_log TO xauusd_app';
    END IF;
END
$$;
"""

_DOWNGRADE_SQL = """
DROP TABLE IF EXISTS ops.data_status_log;
"""


def upgrade() -> None:
    op.execute(_UPGRADE_SQL)


def downgrade() -> None:
    op.execute(_DOWNGRADE_SQL)
