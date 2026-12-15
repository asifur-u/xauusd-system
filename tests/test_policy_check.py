import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import policy_check  # noqa: E402


def test_repo_is_clean() -> None:
    assert policy_check.check() == []


def test_detects_order_call(tmp_path: Path, monkeypatch) -> None:
    pkg = tmp_path / "src" / "xauusd" / "data"
    pkg.mkdir(parents=True)
    (pkg / "bad.py").write_text("mt5.order_send(req)\n")
    monkeypatch.setattr(policy_check, "ROOT", tmp_path)
    monkeypatch.setattr(policy_check, "SRC", tmp_path / "src" / "xauusd")
    assert any("order call" in e for e in policy_check.check())
