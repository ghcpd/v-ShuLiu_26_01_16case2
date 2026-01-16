"""Unified formatting script for the entire codebase.

This script provides a single, consistent entry point for code
formatting. It applies black and isort to all Python files in
app/, tests/, scripts/, and run_tests.py, using configuration
from pyproject.toml.

Usage:
    python scripts/format.py          # Format all files
    python scripts/format.py --check  # Check only, don't modify
"""

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Directories and files to format
TARGETS = [
    ROOT / "app",
    ROOT / "tests",
    ROOT / "scripts",
    ROOT / "run_tests.py",
]


def run_formatter(tool: str, args: list[str], targets: list[Path]) -> int:
    """Run a formatting tool on the specified targets."""
    # Use python -m to run the tool as a module
    cmd = [sys.executable, "-m", tool] + args + [str(p) for p in targets if p.exists()]

    try:
        result = subprocess.run(cmd, check=False)
        return result.returncode
    except Exception as e:
        print(f"Error running {tool}: {e}")
        print(f"Install with: pip install {tool}")
        return 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Format Python code with black and isort"
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check formatting without modifying files",
    )
    args = parser.parse_args()

    print("=" * 70)
    print("Running unified code formatting")
    print("=" * 70)

    # Run isort first (import sorting)
    print("\n[1/2] Running isort...")
    isort_args = ["--profile", "black"]
    if args.check:
        isort_args.append("--check-only")

    isort_exit = run_formatter("isort", isort_args, TARGETS)

    # Run black (code formatting)
    print("\n[2/2] Running black...")
    black_args = []
    if args.check:
        black_args.append("--check")

    black_exit = run_formatter("black", black_args, TARGETS)

    # Report results
    print("\n" + "=" * 70)
    if args.check:
        if isort_exit == 0 and black_exit == 0:
            print("✓ All files are properly formatted")
            return 0
        else:
            print("✗ Some files need formatting")
            print("  Run 'python scripts/format.py' to fix")
            return 1
    else:
        if isort_exit == 0 and black_exit == 0:
            print("✓ Formatting complete")
            return 0
        else:
            print("✗ Formatting encountered errors")
            return 1


if __name__ == "__main__":
    sys.exit(main())
