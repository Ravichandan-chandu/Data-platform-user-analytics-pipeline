# Data Platform User Analytics Pipeline

An end-to-end data pipeline that simulates how an enterprise data platform team monitors user activity across tools like **Databricks**, **Synapse**, **Power BI**, and **Azure Data Factory (ADF)**.

The pipeline covers the full lifecycle: raw log generation → cleaning → SQL storage → KPI computation → interactive Streamlit dashboard.

---

## Architecture

```
generate_logs.py  →  ingest_and_clean.py  →  load_to_db.py  →  04_kpi_queries.py  →  dashboard/app.py
     (Raw CSV)           (Cleaned CSV)          (SQLite DB)         (KPI CSVs)          (Streamlit)
```

---

## Pipeline Steps

| Step | Script | Output |
|------|--------|--------|
| 1. Log Generation | `src/generate_logs.py` | `data/raw/raw_user_logs.csv` |
| 2. Cleaning & Transformation | `src/ingest_and_clean.py` | `data/processed/cleaned_user_logs.csv` |
| 3. Load to Database | `src/load_to_db.py` | `database/user_analytics.db` |
| 4. KPI Computation | `src/04_kpi_queries.py` | `data/processed/kpis/*.csv` |
| 5. Dashboard | `src/dashboard/app.py` | Streamlit UI |

---

## Dataset

- **100,000** simulated user activity records
- **4,001** unique users across **4** platforms
- **12 months** of data (2024)
- Fields: `log_id`, `user_id`, `session_id`, `timestamp`, `platform`, `event_type`, `status`, `duration_seconds`, `department`, `country`, `region`

---

## KPIs Tracked

- **Daily Active Users (DAU)** — unique users per day
- **Monthly Active Users (MAU)** — unique users per month
- **Platform Usage** — event volume per platform
- **Overall Error Rate** — ~20.16% across all events
- **Error Rate by Platform** — breakdown per tool
- **Peak Usage Hours** — top 5 busiest hours of the day
- **Department Activity** — top event types per department
- **Activity by Country** — user reach and event volume by region

---

## Key Findings

| Metric | Value |
|--------|-------|
| Total records | 100,000 |
| Unique users | 4,001 |
| Unique sessions | 36,665 |
| Overall error rate | 20.16% |
| Platform with highest error rate | Power BI (20.27%) |
| Most active platform | Databricks (25,347 events) |

Platform usage is evenly distributed (~25% each), and DAU remains stable throughout the year — indicating consistent platform adoption.

---

## Tech Stack

| Layer | Tools |
|-------|-------|
| Data generation | Python, Faker / random |
| Data processing | Pandas |
| Storage | SQLite3 |
| Analytics | SQL |
| Dashboard | Streamlit, Plotly |

---

## Project Structure

```
data-platform-user-analytics-pipeline/
│
├── data/
│   ├── raw/
│   │   └── raw_user_logs.csv
│   └── processed/
│       ├── cleaned_user_logs.csv
│       └── kpis/
│           ├── daily_active_users.csv
│           ├── monthly_active_users.csv
│           ├── platform_usage.csv
│           ├── overall_error_rate.csv
│           ├── error_by_platform.csv
│           ├── peak_usage_hours.csv
│           ├── department_activity.csv
│           └── activity_by_country.csv
│
├── database/
│   └── user_analytics.db
│
├── src/
│   ├── generate_logs.py
│   ├── ingest_and_clean.py
│   ├── load_to_db.py
│   ├── 04_kpi_queries.py
│   └── dashboard/
│       └── app.py
│
└── README.md
```

---

## How to Run

**1. Install dependencies**
```bash
pip install pandas streamlit plotly
```

**2. Run the pipeline** (from the project root)
```bash
python src/generate_logs.py
python src/ingest_and_clean.py
python src/load_to_db.py
python src/04_kpi_queries.py
```

**3. Launch the dashboard**
```bash
streamlit run src/dashboard/app.py
```

> All scripts must be run from the project root directory so relative paths resolve correctly.

---

## Future Improvements

- Add real-time streaming (Kafka / Azure Event Hub)
- Deploy pipeline and dashboard to cloud (Azure / AWS)
- Add user-level segmentation and cohort analysis
- Introduce dbt for SQL transformation layer
- Automate pipeline with Airflow or Azure Data Factory
