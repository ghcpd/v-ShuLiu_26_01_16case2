"""Unified formatting entry point.

This script runs Black across the whole repository using a
single configuration source (config/formatting_settings.json).
It is intentionally minimal so developers can run one command
to normalize style: ``python scripts/format_all.py``.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Iterable, Sequence

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config" / "formatting_settings.json"


def _load_config() -> dict:
    defaults = {
        "style_tool": "black",
        "line_length": 88,
        "paths": ["app", "tests", "scripts", "run_tests.py"],
    }

    if not CONFIG_PATH.exists():
        return defaults

    with CONFIG_PATH.open("r", encoding="utf-8") as fp:
        try:
            loaded = json.load(fp)
        except json.JSONDecodeError:
            print("formatting_settings.json is invalid; using defaults")
            return defaults

    merged = {**defaults, **loaded}
    # Always ensure required keys exist even if the file is partial.
    merged.setdefault("style_tool", defaults["style_tool"])
    merged.setdefault("line_length", defaults["line_length"])
    merged.setdefault("paths", defaults["paths"])
    return merged


def _black_command(config: dict, paths: Sequence[Path], check: bool) -> list[str]:
    if config.get("style_tool", "black") != "black":
        raise ValueError("Only 'black' is supported as the formatter")

    cmd = ["black", "--line-length", str(config.get("line_length", 88))]
    if check:
        cmd.append("--check")
    cmd.extend(str(path) for path in paths)
    return cmd


def _resolve_paths(path_names: Iterable[str]) -> list[Path]:
    resolved = []
    for name in path_names:
        candidate = ROOT / name
        if candidate.exists():
            resolved.append(candidate)
        else:
            print(f"Skipping missing path: {candidate}")
    return resolved


def main(argv: list[str] | None = None) -> int:
    args = argv or []
    check = "--check" in args

    config = _load_config()
    targets = _resolve_paths(config.get("paths", []))
    if not targets:
        print("No format targets found.")
        return 1

    try:
        command = _black_command(config, targets, check=check)
        return subprocess.call(command)
    except FileNotFoundError:  # pragma: no cover - depends on local env
        print("Black is not installed. Install it with: pip install black")
        return 1
    except ValueError as exc:
        print(exc)
        return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main(sys.argv[1:]))
