"""Unified test entry script for the formatting task.

This script is part of the baseline and must be kept
functionally working. The maintenance task may adjust its
implementation structure, but the overall behavior and
command‑line contract must remain compatible:

* Run from the TASK_ROOT directory with: ``python run_tests.py``.
* Automatically discover and run all tests under ``tests/``.
* Prefer pytest when available; otherwise fall back to unittest.
* Use the process exit code to signal success (0) or failure (non‑0).
"""

from __future__ import annotations

import sys
from pathlib import Path


def _run_pytest(tests_path: Path) -> int:
    try:
        import pytest  # type: ignore
    except Exception:  # ImportError or any other issue
        return -1

    return pytest.main([str(tests_path)])


def _run_unittest(tests_path: Path) -> int:
    import unittest

    # Use default discovery under the tests/ directory.
    loader = unittest.defaultTestLoader
    suite = loader.discover(str(tests_path))
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    return 0 if result.wasSuccessful() else 1


def main(argv: list[str] | None = None) -> int:
    root = Path(__file__).resolve().parent
    tests_path = root / "tests"

    if not tests_path.exists():
        print("tests directory not found:", tests_path)
        return 1

    # Try pytest first.
    code = _run_pytest(tests_path)
    if code >= 0:
        # pytest was available and executed; its exit code is final.
        return code

    print("pytest is not available; falling back to unittest")
    return _run_unittest(tests_path)


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main(sys.argv[1:]))
