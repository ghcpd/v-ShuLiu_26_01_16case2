import datetime
import json

from .reporting import build_daily_report


def run(date_str: str) -> str:
    """Entry point for generating a daily JSON report.

    The implementation produces a JSON report containing the total amount
    and per-category breakdown for the given date.
    """
    if not date_str:
        raise ValueError("date_str is required")

    date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
    result = build_daily_report(date)

    return json.dumps(result, indent=2, sort_keys=True)


if __name__ == "__main__":  # pragma: no cover
    # Minimal manual run for smoke-testing.
    today = datetime.date.today().strftime("%Y-%m-%d")
    print(run(today))
