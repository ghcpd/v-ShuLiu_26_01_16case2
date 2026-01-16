# Daily Reporting Tool - Formatting Workflow

## Overview

This repository contains a daily reporting tool for an internal data team. The codebase now follows a consistent, automated formatting workflow using industry-standard tools.

## Formatting Tools

The project uses:
- **Black**: Code formatter (line length: 88)
- **isort**: Import statement sorter (profile: black)

Configuration is centralized in `pyproject.toml`.

## Unified Formatting Script

### Format All Files

```bash
python scripts/format.py
```

This command formats all Python files in:
- `app/`
- `tests/`
- `scripts/`
- `run_tests.py`

### Check Formatting (CI/CD)

```bash
python scripts/format.py --check
```

Use this in CI/CD pipelines to verify formatting without modifying files. Exit code:
- `0`: All files properly formatted
- `1`: Some files need formatting

## Running Tests

### Basic Test Run

```bash
python run_tests.py
```

The test runner:
- Prefers pytest when available, falls back to unittest
- Auto-discovers tests in `tests/`
- Returns exit code 0 on success, non-zero on failure

### With Coverage

```bash
python -m coverage run -m pytest
python -m coverage report
python -m coverage html  # Generates htmlcov/index.html
```

Current coverage: **95%** for app modules

## Project Structure

```
app/                    # Main application code
  __init__.py
  main.py              # Entry point: run(date_str) -> JSON
  reporting.py         # Daily report aggregation logic
config/
  formatting_settings.json  # Legacy config (see pyproject.toml)
scripts/
  format.py            # Unified formatting script
  format_all.py        # Legacy formatter (kept for reference)
  legacy_format.py     # Historical dry-run script
tests/
  test_baseline_report.py  # Baseline behavioral tests
run_tests.py           # Unified test runner
pyproject.toml         # Tool configuration (black, isort, pytest, coverage)
```

## Development Workflow

1. **Before committing**:
   ```bash
   python scripts/format.py
   python run_tests.py
   ```

2. **Check formatting** (without modifying):
   ```bash
   python scripts/format.py --check
   ```

3. **Run with coverage**:
   ```bash
   python -m coverage run -m pytest
   python -m coverage report
   ```

## Requirements

- Python 3.8+
- Windows 10+

### Install Dependencies

```bash
pip install pytest black isort flake8 coverage
```

## Notes

- Business logic remains unchanged; formatting is purely cosmetic
- The `app.main.run(date_str)` API is backwards compatible
- Legacy scripts (`format_all.py`, `legacy_format.py`) are preserved for reference but deprecated
