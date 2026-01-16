# Daily Reporting Tool — Formatting Workflow

✅ **Business logic is unchanged**; this task focused on **consistent formatting** and a **single entry point** for style tools.

## 🧭 Quickstart

```bash
python run_tests.py               # run tests (prefers pytest, falls back to unittest)
python -m scripts.format_all      # format all first‑party Python code
python scripts/format_all.py --check --diff  # dry‑run formatting with diffs
```

> ℹ️ Tools are configured via `pyproject.toml` (Black, isort, Ruff). A legacy
> `config/formatting_settings.json` remains for compatibility and is read by
> `scripts/format_all.py` when present.

## 🎯 Formatting scope
- `app/`, `tests/`, `scripts/`, `run_tests.py`, `config/`
- `black` for code style (line length 88, Python 3.8+)
- `isort` for import ordering (Black profile)
- `ruff` for lightweight lint/import checks (optional; auto‑fix when not in `--check` mode)

## 🧪 Tests
Baseline tests validate total amounts and per‑category aggregation:
- `tests/test_baseline_report.py` — asserts the JSON contract of `app.main.run`
- `tests/test_reporting.py` — validates `build_daily_report` internals and determinism

## 🔧 Notes
- `.editorconfig` enforces consistent indentation/newlines across editors.
- `scripts/legacy_format.py` remains as a dry‑run printer to show which files *would* be formatted; it now shares target selection with `format_all.py`.

Happy formatting! ✨
