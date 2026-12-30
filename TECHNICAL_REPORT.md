# Technical Report

## Architecture and data flow
The Streamlit entry point `main.py` receives uploaded file objects, passes bytes and names to `salespulse.core.read_dataset`, and uses returned pandas DataFrames for the UI. Cleaning actions call a copy-based function and store the selected copy in session state. Charts and metrics read that state. Download buttons serialize it to CSV and XLSX.

## Algorithms and choices
CSV parsing tries UTF-8 with BOM, UTF-8, CP1252 and Latin-1. The quality table uses pandas dtype, null, sum and distinct-count operations. Cleaning uses `drop_duplicates`, `dropna`, `fillna`, and rename on a copy. Business detection uses case-insensitive column-name substrings and only presents sums for numeric fields. The assistant maps a few question words to predefined calculations and does not evaluate code.

## Dependencies
Streamlit provides the UI, pandas handles data, Plotly Express creates interactive charts, OpenPyXL handles XLSX, NumPy supports numeric operations in the stack, and pytest runs tests. `io.BytesIO` is from Python's standard library.

## Security and performance
No external service receives uploaded data. Uploaded bytes are parsed in process and retained as DataFrames. The preview is limited to 1,000 rows, but parsing and calculations use the full table. No explicit maximum upload size is configured. Deployments outside a trusted local environment need authentication and resource limits.

## Future work
Add explicit file-size limits, Excel worksheet selection, more complete trend/order analytics, downloadable report generation, richer natural-language parsing and UI integration tests.

## Current feature notes

The interface also supports explicit conversion of a selected field to number, text, or date, with failed conversions rejected. EDA chart options include line and pie. Business view aggregates monthly trends when a date field has already been converted to a date type, and ranks a detected product/category/region field when paired with a numeric sales field. Export includes a text analysis summary.

The Business view includes a session-only KPI target for a user-selected numeric column. It compares the selected column's current sum with the entered target and displays progress. It does not save targets across application sessions.

## Latest verified additions (2026-11-14)
- Core export helpers serialize CSV and XLSX; both formats round-trip in tests.
- Dataset session keys include file content digest and worksheet identity.
- Business KPI targets are session-only and compare the selected numeric sum with a user goal.
- Dataset comparison requires unique, nonmissing keys; scenario calculations are explicitly hypothetical.
- The analysis helper produces evidence-backed missingness, duplicate, outlier and correlation observations; question handling is rule-based and constrained.

Latest automated result: 15 passed. Interactive browser verification remains NOT TESTED due to localhost restrictions in this environment.
