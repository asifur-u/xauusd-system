"""Schema lock for migration 0003. No live Postgres required."""

from pathlib import Path

MIGRATION = (
    Path(__file__).resolve().parents[2] / "migrations" / "versions" / "20261217_0003_ops_tables.py"
)
CORE = (
    Path(__file__).resolve().parents[2]
    / "migrations"
    / "versions"
    / "20261217_0002_core_schemas.py"
)


def _source() -> str:
    return MIGRATION.read_text(encoding="utf-8")


def _upgrade_sql() -> str:
    source = _source()
    start = source.index("_UPGRADE_SQL = ")
    end = source.index("_DOWNGRADE_SQL")
    return source[start:end]


def test_revision_follows_core_schema() -> None:
    source = _source()
    assert 'revision: str = "20261217_0003"' in source
    assert 'down_revision: str | None = "20261217_0002"' in source
    core = CORE.read_text(encoding="utf-8")
    assert "ops.kill_switch_events" not in core
    assert "ops.audit_log" not in core


def test_seven_new_tables_and_no_duplicates() -> None:
    sql = _upgrade_sql()
    for table in (
        "ops.users",
        "ops.job_runs",
        "ops.system_logs",
        "ops.notification_logs",
        "ops.kill_switch_events",
        "ops.budgets",
        "ops.audit_log",
    ):
        assert f"CREATE TABLE {table} " in sql
    for existing in ("ops.config_versions", "ops.strategy_versions", "ops.data_status_log"):
        assert f"CREATE TABLE {existing}" not in sql


def test_text_checks_numeric_usd_and_timestamptz() -> None:
    sql = _upgrade_sql()
    assert "CREATE TYPE" not in sql
    assert "CHECK (role IN ('OWNER', 'OPERATOR', 'VIEWER'))" in sql
    assert "CHECK (status IN ('OK', 'LATE', 'FAILED', 'SKIPPED'))" in sql
    assert "CHECK (status IN ('QUEUED', 'SENT', 'FAILED'))" in sql
    assert "CHECK (action IN ('PAUSE', 'RESUME', 'SAFE_MODE', 'RISK_LOCK', 'COST_CAP'))" in sql
    assert "CHECK (period_type IN ('DAY', 'MONTH'))" in sql
    assert "numeric(12, 2)" in sql
    assert "timestamptz" in sql
    assert "timestamp without time zone" not in sql
    assert "float" not in sql.lower()
    assert "double precision" not in sql.lower()


def test_secrets_and_append_only() -> None:
    sql = _upgrade_sql().lower()
    assert "password_hash" in sql
    assert "api_key" not in sql
    assert "equity" not in sql
    assert "broker_password" not in sql
    assert sql.count("password") == sql.count("password_hash")
    raw = _upgrade_sql()
    for table in ("ops.kill_switch_events", "ops.audit_log"):
        assert f"REVOKE UPDATE, DELETE ON TABLE {table} FROM PUBLIC" in raw


def test_keys_and_indexes() -> None:
    sql = _upgrade_sql()
    assert "telegram_chat_id bigint NOT NULL UNIQUE" in sql
    assert "DEFAULT 'Asia/Dhaka'" in sql
    assert "UNIQUE (job_name, scheduled_for)" in sql
    assert "REFERENCES signals.signals (id) ON DELETE RESTRICT" in sql
    assert "WHERE status = 'SENT'" in sql
    assert "(triggered_at DESC)" in sql
    assert "UNIQUE (provider, period_type, period_start)" in sql
    assert "(entity, entity_id)" in sql


def test_downgrade_drops_the_seven_tables() -> None:
    source = _source()
    start = source.index("_DOWNGRADE_SQL")
    down = source[start:]
    for table in (
        "ops.users",
        "ops.job_runs",
        "ops.system_logs",
        "ops.notification_logs",
        "ops.kill_switch_events",
        "ops.budgets",
        "ops.audit_log",
    ):
        assert f"DROP TABLE IF EXISTS {table}" in down
