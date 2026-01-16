"""Legacy formatting helper.

This script simulates an older formatting approach that only
prints which files *should* be formatted but does not
actually change them. It is kept to give the maintainer a
sense of historical baggage that may or may not be removed
or integrated.
"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def find_python_files(base: Path):
    for root, _dirs, files in os.walk(base):
        for name in files:
            if name.endswith(".py"):
                yield Path(root) / name


def main() -> int:
    app_dir = ROOT / "app"
    for path in find_python_files(app_dir):
        print("WOULD FORMAT:", path)
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
