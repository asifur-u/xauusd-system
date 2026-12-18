"""Per-model claim scorecard. No vote-weight column.

Revision ID: 20261219_0012
Revises: 20261218_0011
Create Date: 2026-12-19
"""

from collections.abc import Sequence

from alembic import op  # type: ignore[import-not-found]

revision: str = "20261219_0012"
down_revision: str | None = "20261218_0011"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_UPGRADE_SQL = """
CREATE TABLE ai.scorecard (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    analyst text NOT NULL,
    period_start timestamptz NOT NULL,
    period_end timestamptz NOT NULL,
    claims_correct_pct numeric(7, 4),
    claims_rejected_pct numeric(7, 4),
    direction text,
    later_outcome text,
    recorded_at timestamptz NOT NULL,
    CONSTRAINT scorecard_direction_check
        CHECK (direction IS NULL OR direction IN ('BUY', 'SELL', 'NO TRADE')),
    CONSTRAINT scorecard_outcome_check
        CHECK (
            later_outcome IS NULL
            OR later_outcome IN ('BUY', 'SELL', 'NO TRADE', 'DATA UNAVAILABLE')
        ),
    CONSTRAINT scorecard_pct_range_check
        CHECK (
            (claims_correct_pct IS NULL OR (claims_correct_pct >= 0 AND claims_correct_pct <= 100))
            AND (
                claims_rejected_pct IS NULL
                OR (claims_rejected_pct >= 0 AND claims_rejected_pct <= 100)
            )
        )
);

REVOKE UPDATE, DELETE ON TABLE ai.scorecard FROM PUBLIC
"""

_DOWNGRADE_SQL = """
DROP TABLE IF EXISTS ai.scorecard
"""


def upgrade() -> None:
    op.execute(_UPGRADE_SQL)


def downgrade() -> None:
    op.execute(_DOWNGRADE_SQL)
