"""Schema lock for migration 0004. No live Postgres required."""

from pathlib import Path

MIGRATION = (
    Path(__file__).resolve().parents[2]
    / "migrations"
    / "versions"
    / "20261217_0004_market_tables.py"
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


def test_revision_follows_ops_tables() -> None:
    source = _source()
    assert 'revision: str = "20261217_0004"' in source
    assert 'down_revision: str | None = "20261217_0003"' in source
    core = CORE.read_text(encoding="utf-8")
    assert "id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY" in core
    assert "REFERENCES market.symbols (id) ON DELETE RESTRICT" in core


def test_five_new_tables_and_no_duplicates() -> None:
    sql = _upgrade_sql()
    for table in (
        "market.broker_specs",
        "market.prices",
        "market.sessions",
        "market.market_calendar",
        "market.data_gaps",
    ):
        assert f"CREATE TABLE {table} " in sql
    for existing in ("market.symbols", "market.candles"):
        assert f"CREATE TABLE {existing}" not in sql
    assert "market.ticks" not in sql
    assert "forming" not in sql.lower()


def test_text_checks_numeric_and_clock_types() -> None:
    sql = _upgrade_sql()
    assert "CREATE TYPE" not in sql
    assert "CHECK (data_status IN ('LIVE', 'DELAYED', 'STALE', 'MISSING', 'VERIFIED'))" in sql
    assert "CHECK (name IN ('ASIA', 'LONDON', 'NEW_YORK', 'OVERLAP'))" in sql
    assert "CHECK (status IN ('OPEN', 'CLOSED', 'EARLY_CLOSE'))" in sql
    assert "numeric(18, 5)" in sql
    assert "numeric(18, 2)" in sql
    assert "numeric(12, 2)" in sql
    assert "numeric(10, 2)" in sql
    assert "smallint" in sql
    assert "smallint[]" in sql
    assert "timestamptz" in sql
    assert "local_start time" in sql
    assert "local_end time" in sql
    assert "open_time time" in sql
    assert "close_time time" in sql
    assert "date date" in sql
    assert "timestamp without time zone" not in sql
    assert "float" not in sql.lower()
    assert "double precision" not in sql.lower()


def test_keys_indexes_and_nullability() -> None:
    sql = _upgrade_sql()
    assert "symbol_id bigint NOT NULL REFERENCES market.symbols (id) ON DELETE RESTRICT" in sql
    assert "UNIQUE (symbol_id, valid_from)" in sql
    assert "UNIQUE (symbol_id, source, time)" in sql
    assert "UNIQUE (market, date)" in sql
    assert "(symbol_id, time DESC)" in sql
    assert "(symbol_id, timeframe, filled_at)" in sql
    assert "valid_from timestamptz NOT NULL" in sql
    assert "source text NOT NULL" in sql
    assert "time timestamptz NOT NULL" in sql
    assert "data_status text NOT NULL" in sql
    assert "name text NOT NULL" in sql
    assert "market text NOT NULL" in sql
    assert "date date NOT NULL" in sql
    assert "status text NOT NULL" in sql
    assert "timeframe text NOT NULL" in sql
    assert "gap_start timestamptz NOT NULL" in sql
    assert "gap_end timestamptz NOT NULL" in sql
    assert "detected_at timestamptz NOT NULL" in sql
    assert "valid_to timestamptz," in sql or "valid_to timestamptz\n" in sql
    assert "filled_at timestamptz" in sql
    assert "filled_at timestamptz NOT NULL" not in sql
    assert "note text" in sql
    assert "note text NOT NULL" not in sql


def test_downgrade_drops_the_five_tables() -> None:
    source = _source()
    start = source.index("_DOWNGRADE_SQL")
    down = source[start:]
    for table in (
        "market.data_gaps",
        "market.market_calendar",
        "market.sessions",
        "market.prices",
        "market.broker_specs",
    ):
        assert f"DROP TABLE IF EXISTS {table}" in down
    assert "market.symbols" not in down
    assert "market.candles" not in down
