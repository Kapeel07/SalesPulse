# SalesPulse
https://pulsesales.streamlit.app/

**A local-first analytics workspace for turning CSV and Excel files into clear, reviewable findings.**

SalesPulse brings dataset inspection, data-quality checks, reversible cleaning, exploratory charts, business metrics, and exports into one Streamlit application. It works with general tabular data and only presents business metrics when relevant numeric columns can be identified.

> Project signature: **KKM**

## Project preview

![SalesPulse illustrated cover](docs/media/salespulse-cover.png)

### Workflow preview

![Animated illustration of the SalesPulse workflow](docs/media/salespulse-workflow.gif)

These original graphics illustrate the product workflow. They are concept visuals, and the animation is not a recording of the live application.

## Demo

**Live demo** — Not deployed yet. Run locally using the steps below.
## What it does

- Upload multiple CSV or XLSX files and switch between them during a session.
- Select an Excel worksheet before analysis.
- Review row and column counts, missing cells, duplicates, data types, uniqueness, and completeness by column.
- Filter the overview by date and category where compatible columns are present.
- Explore numeric summaries, correlations, distributions, and selectable Plotly charts.
- Apply data-cleaning operations to a session copy, preview changes, undo, and reset to the uploaded data.
- View evidence-based observations such as missingness, duplicates, potential outliers, and strong numeric associations.
- Inspect relevant business totals, compare datasets by a validated unique key, and calculate clearly labeled proportional scenarios.
- Export cleaned data as CSV or XLSX and download a text analysis report.

### Data handling

Uploads are read by the running app into memory for the active session. SalesPulse has no database or account system in this version. Do not upload confidential or regulated data to a public hosted demo. Use synthetic or otherwise non-sensitive data when sharing the app.

Metrics and observations are descriptive. Column-name-based business metric detection is heuristic, correlation is not causation, and potential outliers require human review. Ask Your Data supports a small, explicit set of local questions; it is not an AI assistant.

## Quick start (Windows PowerShell)

```powershell
git clone https://github.com/<your-username>/SalesPulse.git
cd SalesPulse
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run main.py
```

Open the local URL printed in the terminal, usually `http://localhost:8501`.

### macOS / Linux

```bash
git clone https://github.com/<your-username>/SalesPulse.git
cd SalesPulse
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run main.py
```

## Tests

```bash
python -m pytest -q
```

The tests exercise parsing, worksheet selection, quality reports, cleaning validation, analytics helpers, dataset comparison, scenario calculations, session keys, and export round trips. They do not perform browser-based visual or end-to-end upload testing.

## Deploy for a free public demo

The simplest option for this Streamlit project is [Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud):

1. Push this repository to GitHub.
2. Sign in to Community Cloud and connect your GitHub account.
3. Create an app from this repository and select `main.py` as the app file.
4. Deploy, open the generated URL, and exercise the app with synthetic CSV and XLSX files.
5. Add the URL to the **Demo** section above and your GitHub repository's About links.

Community Cloud is intended for sharing apps and has resource limits. Treat this as a portfolio demo, not a production service for sensitive client data or guaranteed uptime. [Resource limit guidance](https://docs.streamlit.io/knowledge-base/deploy/resource-limits)

GitHub Pages can host a static project landing page, but it cannot run this Python Streamlit application. Link from a Pages portfolio site to the hosted Streamlit demo instead.

## Repository structure

```text
SalesPulse/
├── main.py                 # Streamlit interface and session flows
├── salespulse/
│   ├── analytics.py        # Insights, business metrics, comparison, scenarios
│   └── core.py             # Import, quality, cleaning, state keys, exports
├── test_core.py            # Automated tests
├── requirements.txt        # Runtime and test dependencies
├── README.md               # Project, setup, and deployment guide
└── .gitignore
```

## Portfolio presentation

For a strong profile project, include a short screen recording and screenshots showing the complete workflow: upload, worksheet selection, quality review, cleaning preview and undo, chart exploration, and export. Use synthetic data in public screenshots. Describe the project as a **Streamlit analytics portfolio application** and clearly list the current limitations; do not imply production security, AI-powered analysis, or commercial readiness.

A useful case study or article can cover:

1. The spreadsheet analysis problem and target users.
2. The application workflow and design decisions.
3. How state is isolated per file content and worksheet.
4. How cleaning operations are previewed and reversible.
5. Test coverage and a reproducible synthetic-data walkthrough.
6. Limitations, privacy considerations, and next steps.

## Current limitations

- Data is held in memory and session state; there is no persistent storage, user authentication, or access control.
- Business metrics are inferred from column names and need user interpretation.
- Question answering intentionally supports a narrow set of safe questions.
- Comparison requires a shared unique identifier and can become memory-intensive on large datasets.
- Automated tests cover Python logic, not every browser interaction, responsive layout, or hosted environment.

## Technology

Python · Streamlit · Pandas · NumPy · Plotly · OpenPyXL · Pytest

## License

No license has been selected yet. Until a license is added, standard copyright applies and others should not assume permission to reuse or redistribute this project. Choose a license before inviting contributions or permitting reuse.

