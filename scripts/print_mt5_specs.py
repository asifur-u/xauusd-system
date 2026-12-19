"""Read-only print of XAUUSD and XAGUSD contract fields. No credentials."""

from __future__ import annotations

import importlib
import sys

from xauusd.data.mt5_specs import DATA_UNAVAILABLE, format_specs, read_specs


def main() -> int:
    try:
        terminal = importlib.import_module("MetaTrader5")
    except ImportError:
        print(DATA_UNAVAILABLE)
        return 1
    print(format_specs(read_specs(terminal)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
