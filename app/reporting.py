"""Reporting module for building daily reports.

This module provides functions to load source data and aggregate it
into a daily report with totals and per-category breakdowns.
"""

from typing import Dict, List


def _load_source_data(date) -> List[Dict[str, object]]:
    """Load source data for a given day.

    In this simplified project we generate deterministic rows
    so tests can validate behavior consistently.
    """
    return [
        {"category": "A", "amount": 10.0, "date": date.isoformat()},
        {"category": "B", "amount": 20.5, "date": date.isoformat()},
        {"category": "A", "amount": 5.5, "date": date.isoformat()},
    ]


def build_daily_report(date) -> Dict[str, object]:
    """Build a daily report for the given date.

    Args:
        date: A date object for which to generate the report.

    Returns:
        A dictionary containing:
        - date: ISO formatted date string
        - total_amount: Sum of all amounts
        - by_category: Dictionary mapping category to sum of amounts
    """
    rows = _load_source_data(date)
    summary: Dict[str, float] = {}
    total = 0.0

    for row in rows:
        cat = row["category"]
        amount = float(row["amount"])
        total += amount
        summary[cat] = summary.get(cat, 0.0) + amount

    return {
        "date": date.isoformat(),
        "total_amount": total,
        "by_category": summary,
    }
