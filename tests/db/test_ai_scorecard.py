"""Schema lock for ai.scorecard. No live Postgres. No vote-weight number."""

from pathlib import Path

MIGRATION = (
    Path(__file__).resolve().parents[2]
    / "migrations"
    / "versions"
    / "20261219_0012_ai_scorecard.py"
)


def _upgrade_sql() -> str:
    source = MIGRATION.read_text(encoding="utf-8")
    start = source.index("_UPGRADE_SQL = ")
    end = source.index("_DOWNGRADE_SQL")
    return source[start:end]


def test_revision_follows_ai_claims() -> None:
    text = MIGRATION.read_text(encoding="utf-8")
    assert 'revision: str = "20261219_0012"' in text
    assert 'down_revision: str | None = "20261218_0011"' in text


def test_scorecard_columns_and_text_checks() -> None:
    sql = _upgrade_sql()
    assert "CREATE TYPE" not in sql
    assert "CREATE TABLE ai.scorecard" in sql
    assert "analyst text NOT NULL" in sql
    assert "period_start timestamptz NOT NULL" in sql
    assert "period_end timestamptz NOT NULL" in sql
    assert "claims_correct_pct numeric(7, 4)" in sql
    assert "claims_rejected_pct numeric(7, 4)" in sql
    assert "direction text" in sql
    assert "later_outcome text" in sql
    assert "recorded_at timestamptz NOT NULL" in sql
    assert "CHECK (direction IS NULL OR direction IN ('BUY', 'SELL', 'NO TRADE'))" in sql
    assert "DATA UNAVAILABLE" in sql
    assert "REVOKE UPDATE, DELETE ON TABLE ai.scorecard FROM PUBLIC" in sql
    assert "vote" not in sql.lower()
    assert "weight" not in sql.lower()
    assert "CREATE TYPE" not in sql
    assert "timestamp without time zone" not in sql
    assert "equity" not in sql.lower()
    assert "order_send" not in sql.lower()


def test_downgrade_drops_scorecard() -> None:
    source = MIGRATION.read_text(encoding="utf-8")
    start = source.index("_DOWNGRADE_SQL = ")
    sql = source[start:]
    assert "DROP TABLE IF EXISTS ai.scorecard" in sql
