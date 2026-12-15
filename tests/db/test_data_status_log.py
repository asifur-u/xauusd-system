"""Schema lock for ops.data_status_log. No live Postgres required."""

from pathlib import Path

MIGRATION = (
    Path(__file__).resolve().parents[2]
    / "migrations"
    / "versions"
    / "20261216_0001_ops_data_status_log.py"
)

COLUMNS = (
    "id",
    "feed_name",
    "status",
    "previous_status",
    "last_data_time",
    "age_seconds",
    "detail",
    "observed_at",
)

STATUSES = ("LIVE", "DELAYED", "STALE", "MISSING", "VERIFIED")


def _source() -> str:
    return MIGRATION.read_text(encoding="utf-8")


def _upgrade_sql(source: str) -> str:
    start = source.index("_UPGRADE_SQL = ")
    end = source.index("_DOWNGRADE_SQL")
    return source[start:end]


def test_migration_file_exists() -> None:
    assert MIGRATION.is_file()


def test_columns_and_timestamptz() -> None:
    upgrade = _upgrade_sql(_source())
    for column in COLUMNS:
        assert column in upgrade
    assert "observed_at timestamptz" in upgrade
    assert "last_data_time timestamptz" in upgrade
    assert "ops.data_status_log" in upgrade


def test_status_is_text_check_not_enum() -> None:
    source = _source()
    upgrade = _upgrade_sql(source)
    assert "CREATE TYPE" not in source.upper()
    assert "ENUM" not in upgrade.upper()
    assert "status text NOT NULL" in upgrade
    for status in STATUSES:
        assert f"'{status}'" in upgrade
    assert "data_status_log_status_check" in upgrade
    assert "CHECK (status IN" in upgrade


def test_reversible_downgrade_drops_table() -> None:
    source = _source()
    assert "def downgrade()" in source
    assert "DROP TABLE IF EXISTS ops.data_status_log" in source


def test_app_role_revoke_update_delete() -> None:
    upgrade = _upgrade_sql(_source())
    assert "REVOKE UPDATE, DELETE ON TABLE ops.data_status_log FROM PUBLIC" in upgrade
    assert "REVOKE UPDATE, DELETE ON TABLE ops.data_status_log FROM xauusd_app" in upgrade
    assert "GRANT SELECT, INSERT ON TABLE ops.data_status_log TO xauusd_app" in upgrade
