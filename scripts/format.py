"""Unified code formatting script.

This script provides a single entry point for formatting all Python code
in the repository. It uses Black for code formatting and isort for import
sorting, with configuration read from pyproject.toml.

Usage:
    python scripts/format.py          # Format all Python files
    python scripts/format.py --check  # Check formatting without changing files
    python scripts/format.py --help   # Show help message

The script formats the following directories:
    - app/       (main application code)
    - scripts/   (tooling scripts)
    - tests/     (test files)
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path
from typing import List

# Root directory of the project (parent of scripts/)
ROOT = Path(__file__).resolve().parents[1]

# Directories to format
FORMAT_TARGETS = [
    ROOT / "app",
    ROOT / "scripts",
    ROOT / "tests",
    ROOT / "run_tests.py",
]


def run_command(cmd: List[str], description: str) -> int:
    """Run a command and return its exit code."""
    print(f"\n{'=' * 60}")
    print(f"Running: {description}")
    print(f"Command: {' '.join(cmd)}")
    print("=" * 60)

    try:
        result = subprocess.run(cmd, cwd=ROOT)
        return result.returncode
    except FileNotFoundError:
        print(f"Error: {cmd[0]} is not installed or not in PATH")
        return 1


def format_with_isort(targets: List[Path], check_only: bool = False) -> int:
    """Run isort on the specified targets."""
    cmd = [sys.executable, "-m", "isort"]

    if check_only:
        cmd.extend(["--check-only", "--diff"])

    cmd.extend(str(t) for t in targets)

    return run_command(cmd, "isort (import sorting)")


def format_with_black(targets: List[Path], check_only: bool = False) -> int:
    """Run black on the specified targets."""
    cmd = [sys.executable, "-m", "black"]

    if check_only:
        cmd.append("--check")

    cmd.extend(str(t) for t in targets)

    return run_command(cmd, "black (code formatting)")


def main(argv: List[str] | None = None) -> int:
    """Main entry point for the formatting script."""
    parser = argparse.ArgumentParser(
        description="Format Python code in the repository",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python scripts/format.py          Format all Python files
    python scripts/format.py --check  Check formatting without changes
        """,
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check formatting without modifying files (useful for CI)",
    )

    args = parser.parse_args(argv)
    check_only = args.check

    # Filter to only existing targets
    targets = [t for t in FORMAT_TARGETS if t.exists()]

    if not targets:
        print("No targets found to format!")
        return 1

    print(f"Formatting targets: {[str(t.relative_to(ROOT)) for t in targets]}")

    if check_only:
        print("\n*** CHECK MODE: No files will be modified ***")

    # Run isort first (import sorting)
    isort_code = format_with_isort(targets, check_only)

    # Run black (code formatting)
    black_code = format_with_black(targets, check_only)

    # Summary
    print(f"\n{'=' * 60}")
    print("SUMMARY")
    print("=" * 60)
    print(f"isort: {'PASSED' if isort_code == 0 else 'FAILED'}")
    print(f"black: {'PASSED' if black_code == 0 else 'FAILED'}")

    # Return non-zero if any tool failed
    exit_code = max(isort_code, black_code)

    if exit_code == 0:
        if check_only:
            print("\nAll formatting checks passed!")
        else:
            print("\nFormatting complete!")
    else:
        print("\nSome formatting issues were found.")
        if check_only:
            print("Run 'python scripts/format.py' to fix them.")

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
