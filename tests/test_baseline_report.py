"""Baseline tests for the reporting application.

These tests verify that the core business logic produces the expected
output format and values. Any refactoring or formatting changes must
keep these tests passing.
"""

import json

from app.main import run


def test_run_generates_expected_total():
    """Test that run() produces the correct total amount."""
    output = run("2024-01-01")

    # Verify the total amount is correct (10.0 + 20.5 + 5.5 = 36.0)
    assert '"total_amount": 36.0' in output

    # Verify both categories are present
    assert '"A"' in output
    assert '"B"' in output


def test_run_returns_valid_json():
    """Test that run() returns valid JSON with expected structure."""
    output = run("2024-01-01")
    data = json.loads(output)

    # Verify required fields exist
    assert "date" in data
    assert "total_amount" in data
    assert "by_category" in data

    # Verify date format
    assert data["date"] == "2024-01-01"

    # Verify category breakdown
    assert data["by_category"]["A"] == 15.5  # 10.0 + 5.5
    assert data["by_category"]["B"] == 20.5


def test_run_raises_on_empty_date():
    """Test that run() raises ValueError for empty date string."""
    try:
        run("")
        assert False, "Expected ValueError"
    except ValueError as e:
        assert "date_str is required" in str(e)
