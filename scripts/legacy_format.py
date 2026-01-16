"""Legacy formatting helper (dry‑run).

For backward compatibility, this script only prints which files *would* be
formatted. It now reuses the unified target selection from ``format_all`` so
its output stays in sync with the current workflow.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

try:  # when executed as a module (python -m scripts.legacy_format)
    from .format_all import DEFAULT_TARGETS, ROOT, _iter_existing_targets
except ImportError:  # pragma: no cover - fallback for direct script execution
    SCRIPT_DIR = Path(__file__).resolve().parent
    ROOT = SCRIPT_DIR.parents[1]
    sys.path.insert(0, str(ROOT))
    from scripts.format_all import (  # type: ignore
        DEFAULT_TARGETS,
        _iter_existing_targets,
    )


def find_python_files(base: Path):
    for root, _dirs, files in os.walk(base):
        for name in files:
            if name.endswith(".py"):
                yield Path(root) / name


def main() -> int:
    for target in _iter_existing_targets(DEFAULT_TARGETS):
        path = Path(target)
        if path.is_dir():
            for py_path in find_python_files(path):
                print("WOULD FORMAT:", py_path)
        elif path.is_file() and path.suffix == ".py":
            print("WOULD FORMAT:", path)
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
