"""Legacy formatting helper - DEPRECATED.

This script is deprecated in favor of the unified formatting workflow.
Please use scripts/format.py instead:

    python scripts/format.py          # Format all Python files
    python scripts/format.py --check  # Check formatting without changes

This script is kept for reference but its functionality (listing files
that would be formatted) is now handled by 'python scripts/format.py --check'.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    """Run format check mode to show what would be formatted."""
    print("=" * 60)
    print("NOTE: legacy_format.py is deprecated.")
    print("Use 'python scripts/format.py --check' instead.")
    print("=" * 60)
    print()

    format_script = ROOT / "scripts" / "format.py"
    return subprocess.call([sys.executable, str(format_script), "--check"])


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
