"""Unified formatting entry point.

Usage examples (from TASK_ROOT):

    python -m scripts.format_all          # format in place
    python scripts/format_all.py --check  # dry‑run check
    python scripts/format_all.py --diff   # show diffs (implies --check)

The script prefers `black` for code formatting and can optionally run
`isort` (imports) and `ruff` (lint). Configuration is read from the
project's ``pyproject.toml``; a legacy JSON file under ``config/`` is
honored for `line_length` when present.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Iterable, Sequence

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_TARGETS: tuple[str, ...] = (
    "app",
    "tests",
    "scripts",
    "run_tests.py",
    "config",
)
CONFIG_JSON = ROOT / "config" / "formatting_settings.json"


def _load_format_config() -> dict:
    if not CONFIG_JSON.exists():
        return {}
    try:
        return json.loads(CONFIG_JSON.read_text())
    except Exception:
        # A malformed file should not crash formatting; fall back to defaults.
        return {}


def _iter_existing_targets(targets: Iterable[str]) -> list[str]:
    existing: list[str] = []
    for t in targets:
        path = ROOT / t
        if path.exists():
            existing.append(str(path))
    return existing


def _run_module(module: str, args: Sequence[str]) -> int:
    """Run ``python -m <module>`` with the given args and return the exit code."""

    cmd = [sys.executable, "-m", module, *args]
    try:
        proc = subprocess.run(cmd)
    except FileNotFoundError:  # pragma: no cover - depends on local env
        print(f"{module} is not installed; skipping")
        return 0
    return proc.returncode


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Format the repository consistently.")
    parser.add_argument("paths", nargs="*", help="Optional subset of paths to format")
    parser.add_argument("--check", action="store_true", help="Run in check (no-write) mode")
    parser.add_argument("--diff", action="store_true", help="Show diffs (implies --check)")
    parser.add_argument("--no-isort", action="store_true", help="Skip running isort")
    parser.add_argument("--no-ruff", action="store_true", help="Skip running ruff")
    ns = parser.parse_args(list(argv) if argv is not None else None)

    config = _load_format_config()
    line_length = config.get("line_length")

    targets = ns.paths or _iter_existing_targets(DEFAULT_TARGETS)
    if not targets:
        print("No targets to format")
        return 0

    # isort first (imports), then black (format), then ruff (lint / extra checks)
    exit_code = 0

    if not ns.no_isort:
        isort_args = []
        if ns.check or ns.diff:
            isort_args.append("--check-only")
        if ns.diff:
            isort_args.append("--diff")
        if line_length:
            isort_args += ["--line-length", str(line_length)]
        # Align with black formatting style.
        isort_args += ["--profile", "black"]
        isort_args += targets
        exit_code |= _run_module("isort", isort_args)

    black_args = []
    if ns.diff:
        black_args.append("--diff")
    if ns.check or ns.diff:
        black_args.append("--check")
    if line_length:
        black_args += ["--line-length", str(line_length)]
    black_args += targets
    exit_code |= _run_module("black", black_args)

    if not ns.no_ruff:
        # ``ruff check`` is the canonical subcommand; run with --fix only when not checking.
        ruff_args = ["check"]
        if ns.diff:
            ruff_args.append("--diff")
        if ns.check or ns.diff:
            ruff_args.append("--no-fix")
        else:
            ruff_args.append("--fix")
        ruff_args += targets
        exit_code |= _run_module("ruff", ruff_args)

    print("format_all completed with code", exit_code)
    return exit_code


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
