"""Static policy checks for golden rules. Exit 1 on violation."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "xauusd"

ORDER = re.compile(
    r"\b(order_send|order_check_send|create_order|place_order|submit_order|close_position)\b"
)
FLOAT = re.compile(r"\bfloat\s*\(|:\s*float\b|->\s*float\b")
NAIVE = re.compile(r"datetime\.(now|utcnow)\(\s*\)")
EQUITY = re.compile(r"\b(equity|balance|account_size)\b", re.I)
RISK_DIRS = ("risk", "signals", "validation")


def check() -> list[str]:
    errs: list[str] = []
    for f in SRC.rglob("*.py"):
        rel = f.relative_to(ROOT)
        pkg = f.relative_to(SRC).parts[0] if f.relative_to(SRC).parts else ""
        for i, line in enumerate(f.read_text().splitlines(), 1):
            if line.lstrip().startswith("#"):
                continue
            if ORDER.search(line):
                errs.append(f"{rel}:{i} broker order call forbidden (MANUAL ONLY)")
            if NAIVE.search(line):
                errs.append(f"{rel}:{i} naive datetime; use datetime.now(UTC)")
            if pkg in RISK_DIRS and FLOAT.search(line):
                errs.append(f"{rel}:{i} float in risk code; use Decimal")
            if pkg == "ai" and EQUITY.search(line):
                errs.append(f"{rel}:{i} equity/balance reference in AI package")
    return errs


if __name__ == "__main__":
    problems = check()
    for p in problems:
        print("POLICY VIOLATION:", p)
    print("policy_check:", "FAIL" if problems else "OK")
    sys.exit(1 if problems else 0)
