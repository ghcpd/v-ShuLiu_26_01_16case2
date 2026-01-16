"""Ad‑hoc formatting script.

This script is intentionally inconsistent and only formats a
subset of files. It also mixes responsibilities (formatting
and manual lint‑like checks). The maintenance task should
introduce a cleaner, unified formatting entry point and
remove duplicated or unclear behavior.
"""

import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _run_black_on(path: Path) -> int:
    try:
        return subprocess.call(["black", str(path)])
    except FileNotFoundError:  # pragma: no cover - depends on local env
        print("black is not installed; skipping formatting")
        return 0


def main() -> int:
    app_dir = ROOT / "app"

    # NOTE: This only formats the app directory and ignores
    # tests or scripts. It also hardcodes the tool and does
    # not honor configuration under config/.
    if not app_dir.exists():
        print("app directory not found", app_dir)
        return 1

    exit_code = _run_black_on(app_dir)
    print("format_all.py finished with", exit_code)
    return exit_code


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
