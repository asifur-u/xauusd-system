"""Seed FRED breakeven and fed funds. DFII10 stays in 0009.

Revision ID: 20261217_0010
Revises: 20261217_0009
Create Date: 2026-12-17
"""

from collections.abc import Sequence

from alembic import op  # type: ignore[import-not-found]

revision: str = "20261217_0010"
down_revision: str | None = "20261217_0009"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_UPGRADE_SQL = """
INSERT INTO macro.series_catalog (series_id, name, unit, frequency, source, is_critical)
VALUES
    ('T10YIE', '10-Year Breakeven Inflation Rate', 'percent', 'daily', 'FRED', true),
    ('DFF', 'Federal Funds Effective Rate', 'percent', 'daily', 'FRED', true)
ON CONFLICT (series_id) DO NOTHING
"""

_DOWNGRADE_SQL = """
DELETE FROM macro.yields
WHERE series_id IN ('T10YIE', 'DFF');
DELETE FROM macro.series_catalog
WHERE series_id IN ('T10YIE', 'DFF')
"""


def upgrade() -> None:
    op.execute(_UPGRADE_SQL)


def downgrade() -> None:
    op.execute(_DOWNGRADE_SQL)
