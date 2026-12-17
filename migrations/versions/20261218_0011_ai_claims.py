"""Claim submits and logged discrepancies. No verifier.

Revision ID: 20261218_0011
Revises: 20261217_0010
Create Date: 2026-12-18
"""

from collections.abc import Sequence

from alembic import op  # type: ignore[import-not-found]

revision: str = "20261218_0011"
down_revision: str | None = "20261217_0010"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_UPGRADE_SQL = """
CREATE SCHEMA IF NOT EXISTS ai;

CREATE TABLE ai.claims (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    snapshot_id uuid NOT NULL REFERENCES analysis.snapshots (id) ON DELETE RESTRICT,
    analyst text NOT NULL,
    body jsonb NOT NULL,
    claim_refs jsonb NOT NULL,
    submit_hash char(64) NOT NULL,
    submitted_at timestamptz NOT NULL,
    copy_flag text NOT NULL,
    CONSTRAINT claims_copy_flag_check
        CHECK (copy_flag IN ('OK', 'SUSPECT_COPY'))
);

CREATE TABLE ai.discrepancies (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    claim_id uuid NOT NULL REFERENCES ai.claims (id) ON DELETE RESTRICT,
    path text NOT NULL,
    claimed_text text NOT NULL,
    stored_text text NOT NULL,
    known_at timestamptz NOT NULL
);

REVOKE UPDATE, DELETE ON TABLE ai.discrepancies FROM PUBLIC
"""

_DOWNGRADE_SQL = """
DROP TABLE IF EXISTS ai.discrepancies;
DROP TABLE IF EXISTS ai.claims
"""


def upgrade() -> None:
    op.execute(_UPGRADE_SQL)


def downgrade() -> None:
    op.execute(_DOWNGRADE_SQL)
