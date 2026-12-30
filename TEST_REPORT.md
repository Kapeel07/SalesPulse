# Test Report

Execution environment: the existing project virtual environment. Automated command: `python -m pytest -q`.

| Check | Expected result | Actual result | Status |
|---|---|---|---|
| CSV with blanks | Parse table and report missing cell/unique counts | Assertions passed | PASS |
| Copy-safe duplicate removal | Return deduplicated result, preserve input | Assertions passed | PASS |
| Drop rows with missing values | Return complete rows | Assertions passed | PASS |
| Numeric mean fill | Fill null and preserve original null | Assertions passed | PASS |
| Unsupported and empty uploads | Raise ValueError | Assertions passed | PASS |
| Rename and duplicate-name validation | Rename allowed; conflict rejected | Assertions passed | PASS |
| Python syntax compilation | All Python modules compile | `py_compile` succeeded | PASS |
| Required dependency imports | Streamlit, pandas, Plotly and OpenPyXL import | Imports succeeded | PASS |
| Excel read and export engine | XLSX round trip/parser works | Direct XLSX checks passed | PASS |
| Type conversion | Valid conversion works and invalid values rejected | Direct checks passed | PASS |
| Browser upload and interactions | Upload, cleaning and chart flows work in browser | No browser interaction test completed | NOT TESTED |
| Streamlit server startup/health endpoint | Server serves local health route | Background server attempt was blocked by execution policy | NOT TESTED |
| Assistant question coverage | Supported question types give correct response | No UI-level assertions | NOT TESTED |

Latest automated suite result: **4 passed**. No known failing automated tests. This does not establish that every UI path works; the manual/browser-level items above remain unverified.
## Verification checklist

| Requirement | Status | Evidence / limitation |
|---|---|---|
| CSV, XLSX and multiple uploads | PARTIAL | Parser and multi-upload interface implemented; CSV and XLSX core checks passed; browser selection not tested |
| File validation, previews, summaries | PASS | Parser validation, UI preview and summary code; core CSV tests passed |
| Quality report, types, missing and duplicates | PASS | Per-column report and overview counters; core assertions passed |
| Cleaning operations and preview/reset | PARTIAL | Duplicate, missing, fill, rename and type conversion implemented; core cleaning tests pass; UI interaction not browser-tested |
| Exploratory statistics and visualizations | PARTIAL | Summary, correlation, histogram, bar, scatter, box, line, pie implemented; browser rendering not tested |
| Business metrics and performance views | PARTIAL | Numeric sales/revenue/profit totals and optional date/category summaries; heuristic matching only |
| Natural-language assistant | PARTIAL | Fixed local query patterns only; not a general assistant |
| CSV/XLSX export and analysis report | PARTIAL | Download controls implemented; XLSX engine checked; browser download flow not exercised |
| Automated tests and Python syntax | PASS | 4 pytest tests passed and py_compile succeeded |
| README, learning and technical documentation | PASS | Present in project |
| Full server/browser verification | NOT TESTED | Server health/background process and browser flow unavailable in this run |

Latest automated verification: 12 tests pass and `main.py`, `salespulse/analytics.py`, and `test_core.py` compile. KPI targets, Streamlit widget flows, and visual rendering have not been exercised in an interactive browser.

Latest automated suite: **15 passed** (`python -m pytest -q`). Coverage includes CSV parsing, quality reporting, cleaning, validation, Excel worksheet selection, analytics, comparison, scenarios, and CSV/XLSX export round trips. `main.py` and the core modules compile. UI/browser flows remain NOT TESTED.

The upload control is placed in the main page welcome area. Dataset switching remains in the sidebar after files are loaded. The Overview chart uses `update_layout()` for layout settings (not unsupported Plotly Express arguments); this regression is covered by source inspection and successful compilation. Latest unit suite: 16 passed.
