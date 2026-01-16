import datetime

from app.main import run


def test_run_generates_expected_total():
    output = run("2024-01-01")
    # We only check for a few key substrings to keep the
    # baseline test simple but meaningful.
    assert "\"total_amount\": 36.0" in output
    assert "\"A\"" in output
    assert "\"B\"" in output
