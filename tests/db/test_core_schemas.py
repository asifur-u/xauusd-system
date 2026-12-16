"""Schema lock for migration 0002. No live Postgres required."""

from pathlib import Path

MIGRATION = (
    Path(__file__).resolve().parents[2]
    / "migrations"
    / "versions"
    / "20261217_0002_core_schemas.py"
)


def _upgrade_sql() -> str:
    source = MIGRATION.read_text(encoding="utf-8")
    start = source.index("_UPGRADE_SQL = ")
    end = source.index("_DOWNGRADE_SQL")
    return source[start:end]


def test_migration_uses_text_checks_not_enum_types() -> None:
    sql = _upgrade_sql()
    assert "CREATE TYPE" not in sql
    assert "CHECK (direction IN ('BUY', 'SELL', 'NO TRADE'))" in sql
    assert "NOT VALIDATED" in sql


def test_category_is_only_the_six_score_labels() -> None:
    sql = _upgrade_sql()
    start = sql.index("CONSTRAINT signals_category_check")
    block = sql[start : sql.index("CONSTRAINT signals_source_check")]
    assert "NO TRADE" not in block
    assert "BLOCKED" not in block
    assert "category IS NULL OR" in block
    for label in ("NORMAL", "GOOD", "GREAT", "STRONG", "SUPER STRONG", "PERFECT"):
        assert f"'{label}'" in block


def test_signal_keeps_snapshot_and_versions() -> None:
    sql = _upgrade_sql()
    assert "snapshot_id uuid NOT NULL" in sql
    assert "config_version_id uuid NOT NULL" in sql
    assert "strategy_version_id uuid NOT NULL" in sql
    assert "prompt_set_id uuid NOT NULL" in sql


def test_append_only_tables_revoke_updates() -> None:
    sql = _upgrade_sql()
    for table in (
        "macro.release_revisions",
        "ai.model_runs",
        "signals.signal_events",
        "signals.outcomes",
    ):
        assert f"REVOKE UPDATE, DELETE ON TABLE {table} FROM PUBLIC" in sql


def test_prices_are_numeric_and_times_are_timestamptz() -> None:
    sql = _upgrade_sql()
    assert "numeric(12, 3)" in sql
    assert "timestamptz" in sql
    assert "timestamp without time zone" not in sql
    assert "float" not in sql.lower()
