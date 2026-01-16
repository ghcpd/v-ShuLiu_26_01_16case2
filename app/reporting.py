from typing import Dict, List


# NOTE: This module is deliberately slightly inconsistent in
# spacing, naming and string quoting style. The maintenance
# task is expected to normalize these issues without
# changing the observable behavior.


def _load_source_data(date) -> List[Dict[str, object]]:
    """Pretend to load source data for a given day.

    In this simplified project we just generate some
    deterministic rows so tests can validate behavior.
    """
    return [
        {"category": "A", "amount": 10.0, "date": date.isoformat()},
        {"category": "B", "amount": 20.5, "date": date.isoformat()},
        {"category": "A", "amount": 5.5, "date": date.isoformat()},
    ]


def build_daily_report(date):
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
