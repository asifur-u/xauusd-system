"""Schema lock for ai.claims and ai.discrepancies. No live Postgres."""

from pathlib import Path

MIGRATION = (
    Path(__file__).resolve().parents[2] / "migrations" / "versions" / "20261218_0011_ai_claims.py"
)


def _upgrade_sql() -> str:
    source = MIGRATION.read_text(encoding="utf-8")
    start = source.index("_UPGRADE_SQL = ")
    end = source.index("_DOWNGRADE_SQL")
    return source[start:end]


def test_claims_and_discrepancies_use_text_checks() -> None:
    sql = _upgrade_sql()
    assert 'revision: str = "20261218_0011"' in MIGRATION.read_text(encoding="utf-8")
    assert 'down_revision: str | None = "20261217_0010"' in MIGRATION.read_text(encoding="utf-8")
    assert "CREATE TYPE" not in sql
    assert "CREATE TABLE ai.claims" in sql
    assert "CREATE TABLE ai.discrepancies" in sql
    assert "snapshot_id uuid NOT NULL REFERENCES analysis.snapshots (id) ON DELETE RESTRICT" in sql
    assert "body jsonb NOT NULL" in sql
    assert "claim_refs jsonb NOT NULL" in sql
    assert "submit_hash char(64) NOT NULL" in sql
    assert "submitted_at timestamptz NOT NULL" in sql
    assert "CHECK (copy_flag IN ('OK', 'SUSPECT_COPY'))" in sql
    assert "claim_id uuid NOT NULL REFERENCES ai.claims (id) ON DELETE RESTRICT" in sql
    assert "claimed_text text NOT NULL" in sql
    assert "stored_text text NOT NULL" in sql
    assert "known_at timestamptz NOT NULL" in sql
    assert "REVOKE UPDATE, DELETE ON TABLE ai.discrepancies FROM PUBLIC" in sql
    assert "equity" not in sql.lower()
    assert "timestamp without time zone" not in sql
