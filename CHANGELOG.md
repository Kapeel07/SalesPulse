# Changelog

## 2026-11-14
- Split reusable loading, quality and cleaning logic into `salespulse/core.py`.
- Added resilient multi-file CSV/XLSX workflow, quality reporting, copy-based cleaning preview/apply/reset, exploratory charts, basic business totals, constrained local Q&A and dataset downloads.
- Added test suite, dependency list and project documentation.

## Latest development
Content-hashed dataset keys prevent state reuse when a same-named upload changes. Core export helpers now create CSV/XLSX bytes; tests reopen both formats and compare the data. Latest suite result: 15 passed. Browser checks remain outstanding.
