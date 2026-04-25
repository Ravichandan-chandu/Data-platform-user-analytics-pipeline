import sqlite3
import pandas as pd
import os

DB_PATH = "database/user_analytics.db"
KPI_DIR = "data/processed/kpis"


def save_kpi(df, filename, title):
    path = os.path.join(KPI_DIR, filename)
    df.to_csv(path, index=False)
    print(f"\n{title}:")
    print(df.head() if len(df) > 10 else df)


def run_kpis():
    os.makedirs(KPI_DIR, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:

        # KPI 1 — Daily Active Users
        dau = pd.read_sql_query("""
            SELECT event_date,
                   COUNT(DISTINCT user_id) AS active_users
            FROM user_logs
            GROUP BY event_date
            ORDER BY event_date
        """, conn)
        save_kpi(dau, "daily_active_users.csv", "Daily Active Users")

        # KPI 2 — Monthly Active Users
        mau = pd.read_sql_query("""
            SELECT month,
                   COUNT(DISTINCT user_id) AS active_users
            FROM user_logs
            GROUP BY month
            ORDER BY month
        """, conn)
        save_kpi(mau, "monthly_active_users.csv", "Monthly Active Users")

        # KPI 3 — Platform Usage
        platform_usage = pd.read_sql_query("""
            SELECT platform,
                   COUNT(*) AS total_events
            FROM user_logs
            GROUP BY platform
            ORDER BY total_events DESC
        """, conn)
        save_kpi(platform_usage, "platform_usage.csv", "Platform Usage")

        # KPI 4 — Overall Error Rate
        error_rate = pd.read_sql_query("""
            SELECT 
                ROUND(
                    COUNT(CASE WHEN status != 'success' THEN 1 END) * 100.0 / COUNT(*),
                    2
                ) AS error_rate_pct
            FROM user_logs
        """, conn)
        save_kpi(error_rate, "overall_error_rate.csv", "Overall Error Rate (%)")

        # KPI 5 — Error Rate by Platform
        error_by_platform = pd.read_sql_query("""
            SELECT platform,
                   COUNT(*) AS total_events,
                   SUM(is_error) AS error_events,
                   ROUND(SUM(is_error) * 100.0 / COUNT(*), 2) AS error_rate_pct
            FROM user_logs
            GROUP BY platform
            ORDER BY error_rate_pct DESC
        """, conn)
        save_kpi(error_by_platform, "error_by_platform.csv", "Error Rate by Platform")

        # KPI 6 — Peak Usage Hours
        peak_hours = pd.read_sql_query("""
            SELECT hour_of_day,
                   COUNT(*) AS event_count
            FROM user_logs
            GROUP BY hour_of_day
            ORDER BY event_count DESC
            LIMIT 5
        """, conn)
        save_kpi(peak_hours, "peak_usage_hours.csv", "Peak Usage Hours")

        # KPI 7 — Top Actions by Department
        dept_actions = pd.read_sql_query("""
            SELECT department,
                   event_type,
                   COUNT(*) AS event_count
            FROM user_logs
            GROUP BY department, event_type
            ORDER BY department, event_count DESC
        """, conn)
        save_kpi(dept_actions, "department_activity.csv", "Top Actions by Department")

        # KPI 8 — Activity by Country
        country_activity = pd.read_sql_query("""
            SELECT country,
                   COUNT(DISTINCT user_id) AS unique_users,
                   COUNT(*) AS total_events
            FROM user_logs
            GROUP BY country
            ORDER BY total_events DESC
        """, conn)
        save_kpi(country_activity, "activity_by_country.csv", "Activity by Country")

    print(f"\nAll KPI files saved in: {KPI_DIR}")


if __name__ == "__main__":
    run_kpis()