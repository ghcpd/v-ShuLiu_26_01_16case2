import datetime

from app import reporting


def test_build_daily_report_structure_and_totals():
    date = datetime.date(2024, 1, 1)
    report = reporting.build_daily_report(date)

    assert report["date"] == date.isoformat()
    assert report["total_amount"] == 36.0
    assert report["by_category"] == {"A": 15.5, "B": 20.5}


def test_load_source_data_is_deterministic():
    date = datetime.date(2024, 1, 1)
    rows = reporting._load_source_data(date)  # type: ignore[attr-defined]
    assert all(row["date"] == date.isoformat() for row in rows)
    assert sum(float(row["amount"]) for row in rows) == 36.0
