"""Legacy formatting script - DEPRECATED.

This script is deprecated in favor of the unified formatting workflow.
Please use scripts/format.py instead:

    python scripts/format.py          # Format all Python files
    python scripts/format.py --check  # Check formatting without changes

This wrapper now delegates to the new format.py script for backward
compatibility.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    """Delegate to the new unified format script."""
    print("=" * 60)
    print("NOTE: format_all.py is deprecated.")
    print("Please use 'python scripts/format.py' instead.")
    print("=" * 60)
    print()

    format_script = ROOT / "scripts" / "format.py"
    return subprocess.call([sys.executable, str(format_script)])


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
