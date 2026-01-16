import json

from app.main import run


def test_run_generates_expected_totals_and_categories():
    output = run("2024-01-01")
    data = json.loads(output)

    assert data["date"] == "2024-01-01"
    assert data["total_amount"] == 36.0
    assert data["by_category"] == {"A": 15.5, "B": 20.5}


def test_run_requires_date_str():
    # Empty strings should raise to prevent ambiguous behavior.
    try:
        run("")
    except ValueError:
        return
    assert False, "Expected ValueError for empty date_str"
