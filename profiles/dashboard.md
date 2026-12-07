# Profile: dashboard

## Extra intake questions
- Where does the data come from (spreadsheet, CSV exports, an app, a database, an API)? Can you give a sample?
- How often does it change, and how fresh must the dashboard be?
- Which three questions should the dashboard answer at a glance?
- Who looks at it? Just you, or shared?

## Default stack (pick one during the design stage)
| Situation | Default |
| --- | --- |
| Personal or internal, data-heavy, fast to build | **Python + Streamlit + pandas + Plotly**, data from files or APIs, SQLite for caching |
| Polished, shareable, or part of a web app | Use `web-app.md` with Recharts |

## Typical structure
- One overview page answering the three key questions (summary numbers first, then charts), plus one or two detail pages.
- A separate `data/` layer that loads, cleans and caches data. Charts never read raw sources directly.

## Typical release shape
- **R0 Setup,** plus getting real sample data from the owner.
- **R1 Slice:** load real data, show one correct number and one chart, running where the owner will use it.
- **R2 Overview:** all key numbers and charts, with filters.
- **R3 Details and refresh:** drill-down pages, and scheduled or manual refresh.
- **R4 Polish and share:** layout pass, export, and access (if shared).

## Done looks like
- The numbers match a manual calculation on the sample data. Write a test for this.
- The dashboard loads within a few seconds.
- It shows when the data was last updated.

## Pitfalls
- Building charts before the data is clean. Clean the data first and test the math.
- Too many charts. Every chart must answer a question from the brief.
- Invented sample data mistaken for real data. Label examples clearly.

## Quality and security defaults
- **Python and Streamlit:**
  - `check`: ruff format --check, ruff (including `S` security rules), mypy, pytest with coverage, gitleaks, size check
  - `audit`: pip-audit, OSV-Scanner, Semgrep and bandit
- **React:** see `web-app.md`.
- **Key tests:** every number on the dashboard is checked against a hand calculation on sample data. Data cleaning has edge-case tests (missing values, duplicates, time zones).
- **Threat model staples:**
  - data-source credentials kept server-side
  - read-only access to sources where possible
  - no personal data in logs
  - access control if shared
- **QA staples:** the data freshness label is correct, filters combine correctly, and it loads in a few seconds.

## Distribution defaults
- **Personal:** runs locally or on a private network, with a scheduled refresh.
- **Shared:** a hosted app behind login (for example Streamlit Community Cloud with auth, or an internal server), or a scheduled PDF or email snapshot.
