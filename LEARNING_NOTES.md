# SalesPulse Learning Notes

This guide describes the code that is currently in this project. Read it alongside `main.py` and `salespulse/core.py`.

## 1. Architecture and data flow

```text
Browser upload -> main.py -> read_dataset() -> pandas DataFrame
                                      |             |
                                      +-> quality_report() -> quality tab
                                                    +-> clean() -> preview -> Apply -> session copy
                                                    +-> Plotly/statistics/business/Q&A
                                                    +-> CSV/XLSX download
```

The browser sends file bytes to the Streamlit Python process. The app parses the bytes into a DataFrame (a table in pandas), then other functions inspect or return transformed copies. The uploaded file itself is not edited. Streamlit session state keeps the currently applied cleaning result while the page reruns.

### Important files
- `main.py`: user interface, upload loop, tabs, chart selection, session state, query routing and downloads.
- `salespulse/core.py`: supported-file validation, CSV/XLSX parsing, quality table and copy-based cleaning operations.
- `test_core.py`: automated checks for parsing, quality counts, cleaning and validation.
- `requirements.txt`: packages needed by the program.
- `README.md`: installation and use.
- `TECHNICAL_REPORT.md`, `TEST_REPORT.md`, and `CHANGELOG.md`: technical decisions, evidence and development history.

## 2. Python fundamentals in this project

- **Variables and types:** `df` refers to a DataFrame; `file.name` is text; `len(df)` is an integer; `files` is a list-like collection; `None` means no selected value.
- **Lists:** `nums`, `cats`, and the operation choices are ordered collections. `list(df.columns)` makes the labels usable in a Streamlit select box.
- **Dictionaries:** `mapping` connects a visible cleaning label to an internal operation name. `st.session_state` behaves like a key/value dictionary.
- **Tuples:** `df.shape` returns `(rows, columns)`, a fixed pair.
- **Conditions:** `if` selects behavior for file types, cleaning operations and questions.
- **Loops:** `for file in files` handles every uploaded file. The encoding loop tries CSV codecs in order. List comprehensions build selected column names and results.
- **Functions:** `read_dataset`, `quality_report` and `clean` each package a reusable task. Parameters are values supplied by the caller; `return` sends the result back.
- **Imports and modules:** `from salespulse.core import ...` makes reusable functions available to the UI. `salespulse` is a Python package directory (Python supports namespace packages even without `__init__.py`).
- **Exceptions:** `try/except` turns parsing problems into an error shown for that file. `ValueError` describes expected validation failures. The parser's empty-file exception is translated into a friendlier message.
- **File handling:** `BytesIO` wraps uploaded bytes as a file-like object so pandas can read it without writing a temporary file.
- **Type hints:** `name: str`, `data: bytes` and `-> pd.DataFrame` document the intended input/output of `read_dataset`; Python does not enforce these hints at runtime.
- **Classes:** The project does not define its own classes. It uses library objects such as pandas DataFrames.

## 3. Libraries

- **Streamlit (`st`)** turns Python calls into a local web interface: uploader, tabs, metrics, tables, inputs, buttons and downloads.
- **Pandas (`pd`)** reads and analyzes tabular data and produces DataFrames.
- **NumPy** supports numerical arrays and operations used internally by the scientific Python stack; the app does not call NumPy directly in the current implementation.
- **Plotly Express (`px`)** builds interactive histograms, bars, scatter plots, box plots and the correlation heatmap.
- **OpenPyXL** is the engine used by pandas to read and write `.xlsx` workbooks.
- **Pytest** finds `test_...` functions and checks their assertions.
- **BytesIO** is a built-in Python I/O utility, not an installed dependency.

## 4. Pandas operations used

- `pd.read_csv` parses CSV data; `pd.read_excel` reads the first worksheet of an Excel file.
- A `DataFrame` stores rows and columns. `shape` returns row and column counts; `columns` stores labels; `dtypes` reports each column's inferred type.
- `isna()` marks missing cells. `sum()` counts true values by column and across the table. `mean()` calculates a numeric average.
- `duplicated()` marks repeated rows; `drop_duplicates()` returns a table without repeated rows.
- `dropna()` returns rows without missing entries. `fillna()` fills gaps. `rename()` changes labels.
- `nunique()` counts distinct values. `select_dtypes()` selects columns by type. `describe()` creates numeric or mixed-column summaries. `corr()` calculates pairwise numeric correlation.
- `mode()` finds the most frequent value. `to_csv()` and `to_excel()` serialize results for download.
- `groupby()` is a useful pandas method, but the current project does not use it.

## 5. Feature-by-feature explanation

### Upload and validation
`main.py` calls `st.file_uploader` with CSV/XLSX types and multiple selection. `read_dataset(name, data)` checks extension and empty bytes, then parses. CSV uses an ordered encoding fallback. It produces a DataFrame; unsupported and structurally empty files produce clear errors. Each file is caught independently, so one bad upload does not stop other files. Excel currently reads the first sheet.

### Overview and quality
The Overview uses `shape`, `isna().sum().sum()` and `duplicated().sum()` and shows at most 1,000 preview rows. `quality_report(df)` produces one row per column with its type, missing count, missing percentage and number of nonmissing distinct values. It reads data and does not mutate it.

### Cleaning
`clean(df, operation, column, strategy, value)` starts with `df.copy()`. It then removes duplicate rows, drops incomplete rows, fills one selected column, or renames one column. Numeric mean/median strategies coerce values to numbers for calculation; mode picks the first most common nonmissing value; constant uses the entered value. Invalid columns and conflicting names raise `ValueError`. The UI displays a preview; Apply saves it to session state; Reset restores the uploaded DataFrame. The source object remains intact.

### Exploratory analysis and charts
`select_dtypes(include='number')` finds numerical columns; `describe().T` shows summary statistics. Two or more numeric columns enable a correlation heatmap. The user selects a chart and x column; a numeric y selector is offered when available. Plotly creates the selected chart interactively.

### Business and sales analysis
The UI searches lowercased column labels for `sales`, `revenue`, or `profit`, and shows a sum if the matched field is numeric. This is a simple name heuristic. It does not infer units, currency, order count or average order value, so those metrics are not claimed.

### Dataset assistant
The assistant routes the words `missing`, `summarize`, `average` and `mean` to fixed calculations. It never evaluates Python supplied in a question and does not send data to an external model. Other questions receive a capability explanation. This is a constrained command helper, not full conversational language understanding.

### Export
The current session copy is passed to `to_csv` or `to_excel` and exposed as a download. Excel output uses OpenPyXL via pandas. Export is based on the cleaned DataFrame visible in the app.

## 6. Learning exercises

Try these before looking at the answers:
1. What does `df.shape` contain?
2. Why does `clean()` make a copy?
3. How does `quality_report` calculate missing percentage?
4. Add a query that reports the maximum of numeric sales columns.
5. Add a date column selector and group values by month.
6. What should the app do if there are no numeric columns?
7. Add a test that proves a CSV with a BOM is parsed correctly.

### Answers / hints
1. A tuple `(row_count, column_count)`. 2. So a preview or operation does not silently alter the original input. 3. `isna().mean() * 100`; booleans are averaged as 0/1. 4. Reuse the validated column selection and call `.max()` only on numeric columns. 5. Parse dates explicitly and use a time grouping after validating the selected column. 6. Hide numeric-only charts and show an explanatory message. 7. Encode a small CSV with `utf-8-sig` and pass its bytes to `read_dataset`.

## 7. Interview preparation

**Why separate core functions from the UI?** This makes parsing and cleaning reusable and easier to test independently.

**How are missing values counted?** `df.isna()` creates a boolean table; summing it counts missing cells per column, and another sum gives the total.

**How do you avoid changing user data unexpectedly?** Cleaning starts from a DataFrame copy and the UI requires an explicit Apply action.

**How does the app handle CSV encodings?** It tries common encodings in sequence and reports a parser/validation error if it cannot produce a table.

**How are the business metrics chosen?** The app matches likely field names, checks for numeric dtype and only then sums; this is useful but heuristic.

**What does the test suite cover?** Core loading, quality counts, copy behavior and validation. It does not automate visual browser interaction or every Excel path.

**What are the main limitations?** One worksheet is read, upload size is not capped, business-name matching is simple, natural-language support is narrow, and reports are not yet exported as a separate document.

Newer implementation notes: `clean(..., "convert_type", ...)` validates number, text, or date conversions and returns a copy. The Explore tab includes six chart families. Business aggregation uses `groupby()` to produce monthly and category summaries when the corresponding suitable columns exist. The Export tab creates a downloadable text report alongside CSV/XLSX.

## KPI target example
In the Business workspace, select a numeric `Revenue` column and enter a target of 10,000. The displayed actual is the sum of the selected column in the current working dataset. The progress bar is capped at 100%; targets are kept only in Streamlit session state. This is a simple comparison, not a forecast.

## Power BI-inspired dashboard update
The Overview now includes optional date-range and category-value filters. Its row count, completeness chart, findings, preview, and business totals use the filtered working table; the row card explicitly identifies the filtered view. Numeric business totals appear only when a numeric column name matches the relevant metric. The Explore chart picker now includes area and donut charts in addition to histogram, bar, scatter, box and line. Shared Plotly layout styling uses responsive sizing, a white canvas, consistent font/color, gridlines and restrained margins.
