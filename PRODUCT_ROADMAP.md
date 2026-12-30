# Product Roadmap

## Current state (2026-11-14)

### Implemented
- CSV/XLSX loading, including worksheet discovery and a worksheet picker in the upload interface.
- Multi-file upload control with a dataset selector.
- Overview, quality, cleaning, explore, business, ask and export views.
- Data quality counts, missingness, completeness, uniqueness, constant-column/high-missingness warnings.
- Copy-based duplicate/missing/fill/rename/type conversion operations with preview and reset.
- Descriptive statistics, correlation and interactive Plotly chart options.
- Heuristic numeric revenue/sales/profit totals, monthly trend and category ranking.
- Limited local question routing and CSV/XLSX/text report downloads.

### Remaining, ordered
1. Connect sidebar workspace navigation cleanly; isolate session state by upload content and worksheet; maintain cleaning undo history.
2. Improve data validation, outlier diagnostics, recommendations, insight evidence and error handling.
3. Add validated business-field mapping, expenses/customers/inventory analysis and metric explanations.
4. Expand assistant/chart request handling with strict supported-operation parsing.
5. Add reliable dataset comparison, saved workspace metadata and KPI goals.
6. Add what-if scenarios and alerts. Forecast only after enough history and a validated method.
7. Add browser-level verification, responsive visual QA and resource limits.

Advanced features remain unimplemented until their calculations can be validated. No continuous monitoring or predictive AI is claimed.

## Latest increment
- Business workspace now lets users select a numeric column, enter a session-only target, and see current sum versus target progress. The interface labels the scope and does not claim persistence across sessions.
- Validation after this change: 12 automated tests pass; app/core syntax compilation passes. UI interaction remains unverified in a browser.
