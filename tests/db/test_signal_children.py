"""Schema lock for migration 0005. No live Postgres required."""

from pathlib import Path

MIGRATION = (
    Path(__file__).resolve().parents[2]
    / "migrations"
    / "versions"
    / "20261217_0005_signal_children.py"
)
CORE = (
    Path(__file__).resolve().parents[2]
    / "migrations"
    / "versions"
    / "20261217_0002_core_schemas.py"
)

_MODULES = ", ".join(f"'M{n}'" for n in range(1, 30))


def _source() -> str:
    return MIGRATION.read_text(encoding="utf-8")


def _upgrade_sql() -> str:
    source = _source()
    start = source.index("_UPGRADE_SQL = ")
    end = source.index("_DOWNGRADE_SQL")
    return source[start:end]


def test_revision_follows_market_tables() -> None:
    source = _source()
    assert 'revision: str = "20261217_0005"' in source
    assert 'down_revision: str | None = "20261217_0004"' in source
    core = CORE.read_text(encoding="utf-8")
    assert "id uuid PRIMARY KEY" in core
    assert "REFERENCES signals.signals (id) ON DELETE RESTRICT" in core


def test_six_new_tables_and_no_duplicates() -> None:
    sql = _upgrade_sql()
    for table in (
        "signals.score_components",
        "signals.green_checks",
        "signals.evidence",
        "signals.invalidations",
        "signals.risk_plans",
        "signals.alerts",
    ):
        assert f"CREATE TABLE {table} " in sql
    for existing in ("signals.signals", "signals.signal_events", "signals.outcomes"):
        assert f"CREATE TABLE {existing}" not in sql


def test_text_checks_numeric_and_clock_types() -> None:
    sql = _upgrade_sql()
    compact = " ".join(sql.split())
    assert "CREATE TYPE" not in sql
    assert f"CHECK (module IN ( {_MODULES} ))" in compact
    assert "CHECK (data_status IN ('LIVE', 'DELAYED', 'STALE', 'MISSING', 'VERIFIED'))" in sql
    assert "CHECK (check_no BETWEEN 1 AND 11)" in sql
    assert "CHECK (status IN ('PASS', 'FAIL', 'PENDING', 'DATA UNAVAILABLE'))" in sql
    assert "CHECK (side IN ('SUPPORT', 'OPPOSE'))" in sql
    assert "CHECK (channel IN ('TELEGRAM', 'DASHBOARD'))" in sql
    assert "delivery_status text" in sql
    assert "delivery_status text NOT NULL" not in sql
    assert "CHECK (delivery_status" not in sql
    assert "numeric(10, 4)" in sql
    assert "numeric(7, 4)" in sql
    assert "numeric(18, 5)" in sql
    assert "smallint" in sql
    assert "timestamptz" in sql
    assert "jsonb" in sql
    assert '"text" text' in sql
    assert "timestamp without time zone" not in sql
    assert "float" not in sql.lower()
    assert "double precision" not in sql.lower()
    assert "equity" not in sql.lower()


def test_keys_indexes_and_nullability() -> None:
    sql = _upgrade_sql()
    ref = "signal_id uuid NOT NULL REFERENCES signals.signals (id) ON DELETE RESTRICT"
    assert sql.count(ref) == 5
    assert "PRIMARY KEY (signal_id, module, name)" in sql
    assert "PRIMARY KEY (signal_id, check_no)" in sql
    pk = "signal_id uuid NOT NULL PRIMARY KEY REFERENCES signals.signals (id) ON DELETE RESTRICT"
    assert pk in sql
    assert "id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY" in sql
    assert "module text NOT NULL" in sql
    assert "name text NOT NULL" in sql
    assert "data_status text NOT NULL" in sql
    assert "check_no smallint NOT NULL" in sql
    assert "status text NOT NULL" in sql
    assert "side text NOT NULL" in sql
    assert "channel text NOT NULL" in sql
    assert "detail text" in sql
    assert "detail text NOT NULL" not in sql
    assert "data_ref jsonb" in sql
    assert "data_ref jsonb NOT NULL" not in sql
    assert "condition_expr jsonb" in sql
    assert "condition_expr jsonb NOT NULL" not in sql
    assert "triggered_at timestamptz" in sql
    assert "triggered_at timestamptz NOT NULL" not in sql
    assert "block_reason text" in sql
    assert "block_reason text NOT NULL" not in sql
    assert "kind text" in sql
    assert "kind text NOT NULL" not in sql
    assert "sent_at timestamptz" in sql
    assert "sent_at timestamptz NOT NULL" not in sql
    assert "message_hash text" in sql
    assert "message_hash text NOT NULL" not in sql
    assert "dedupe_key text UNIQUE" in sql
    assert "dedupe_key text NOT NULL" not in sql
    assert "(signal_id, side)" in sql
    assert "ON signals.invalidations (signal_id)" in sql


def test_revoke_and_downgrade() -> None:
    source = _source()
    upgrade = _upgrade_sql()
    for table in (
        "signals.score_components",
        "signals.green_checks",
        "signals.evidence",
        "signals.invalidations",
        "signals.risk_plans",
        "signals.alerts",
    ):
        assert f"REVOKE UPDATE, DELETE ON TABLE {table} FROM PUBLIC;" in upgrade
    start = source.index("_DOWNGRADE_SQL")
    down = source[start:]
    for table in (
        "signals.alerts",
        "signals.risk_plans",
        "signals.invalidations",
        "signals.evidence",
        "signals.green_checks",
        "signals.score_components",
    ):
        assert f"DROP TABLE IF EXISTS {table}" in down
    assert "signals.signals" not in down
    assert "signals.signal_events" not in down
    assert "signals.outcomes" not in down
