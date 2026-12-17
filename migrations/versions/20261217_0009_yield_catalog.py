"""Seed the three FRED yield series.

Revision ID: 20261217_0009
Revises: 20261217_0008
Create Date: 2026-12-17
"""

from collections.abc import Sequence

from alembic import op  # type: ignore[import-not-found]

revision: str = "20261217_0009"
down_revision: str | None = "20261217_0008"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_UPGRADE_SQL = """
INSERT INTO macro.series_catalog (series_id, name, unit, frequency, source, is_critical)
VALUES
    ('DGS2', 'US 2-Year Treasury', 'percent', 'daily', 'FRED', true),
    ('DGS10', 'US 10-Year Treasury', 'percent', 'daily', 'FRED', true),
    ('DFII10', 'US 10-Year Real Yield', 'percent', 'daily', 'FRED', true)
ON CONFLICT (series_id) DO NOTHING
"""

_DOWNGRADE_SQL = """
DELETE FROM macro.yields
WHERE series_id IN ('DGS2', 'DGS10', 'DFII10');
DELETE FROM macro.series_catalog
WHERE series_id IN ('DGS2', 'DGS10', 'DFII10')
"""


def upgrade() -> None:
    op.execute(_UPGRADE_SQL)


def downgrade() -> None:
    op.execute(_DOWNGRADE_SQL)
