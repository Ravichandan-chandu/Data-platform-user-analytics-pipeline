import streamlit as st
import pandas as pd
import plotly.express as px
import os

KPI_DIR = "data/processed/kpis"

st.set_page_config(
    page_title="Data Platform Analytics",
    layout="wide"
)

st.title("Data Platform User Analytics")
st.caption("Internal analytics dashboard — simulated enterprise data platform logs")
st.markdown("---")


# ---------- Load Function ----------
@st.cache_data
def load(filename):
    path = os.path.join(KPI_DIR, filename)

    if not os.path.exists(path):
        st.error(f"Missing file: {filename}")
        st.stop()

    df = pd.read_csv(path)
    return df


# ---------- Load All Data ----------
dau = load("daily_active_users.csv")
mau = load("monthly_active_users.csv")
platform_usage = load("platform_usage.csv")
error_rate = load("overall_error_rate.csv")
error_by_platform = load("error_by_platform.csv")
peak_hours = load("peak_usage_hours.csv")
dept_actions = load("department_activity.csv")
country_activity = load("activity_by_country.csv")

# Fix date parsing
dau["event_date"] = pd.to_datetime(dau["event_date"])


# ---------- KPI CARDS ----------
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Events", f"{platform_usage['total_events'].sum():,}")
col2.metric("Unique Users", f"{mau['active_users'].max():,}")
col3.metric("Error Rate (%)", f"{error_rate['error_rate_pct'].values[0]}%")
col4.metric("Platforms", len(platform_usage))

st.markdown("---")


# ---------- KEY INSIGHTS ----------
st.subheader("Key Insights")

top_platform = platform_usage.iloc[0]["platform"]
error = error_rate["error_rate_pct"].values[0]
peak_hour = peak_hours.iloc[0]["hour_of_day"]

st.write(f"- Most used platform: **{top_platform}**")
st.write(f"- Overall error rate: **{error}%**")
st.write(f"- Peak usage hour: **{peak_hour}:00**")

st.markdown("---")


# ---------- ROW 1 ----------
col1, col2 = st.columns(2)

with col1:
    st.subheader("Daily Active Users")
    fig = px.line(
        dau,
        x="event_date",
        y="active_users",
        labels={"event_date": "Date", "active_users": "Active Users"}
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Platform Usage")
    fig = px.bar(
        platform_usage,
        x="platform",
        y="total_events",
        color="platform"
    )
    st.plotly_chart(fig, use_container_width=True)


# ---------- ROW 2 ----------
col1, col2 = st.columns(2)

with col1:
    st.subheader("Monthly Active Users")
    fig = px.bar(
        mau,
        x="month",
        y="active_users"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Error Rate by Platform (%)")
    fig = px.bar(
        error_by_platform,
        x="platform",
        y="error_rate_pct",
        color="platform"
    )
    st.plotly_chart(fig, use_container_width=True)


# ---------- ROW 3 ----------
col1, col2 = st.columns(2)

with col1:
    st.subheader("Peak Usage Hours")
    fig = px.bar(
        peak_hours.sort_values("hour_of_day"),
        x="hour_of_day",
        y="event_count"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Activity by Country")
    fig = px.bar(
        country_activity,
        x="country",
        y="total_events",
        color="country"
    )
    st.plotly_chart(fig, use_container_width=True)


# ---------- ROW 4 ----------
st.markdown("---")
st.subheader("Top Actions by Department")

departments = sorted(dept_actions["department"].unique())
selected = st.selectbox("Select Department", departments)

filtered = dept_actions[dept_actions["department"] == selected].sort_values(
    "event_count", ascending=False
)

fig = px.bar(
    filtered,
    x="event_type",
    y="event_count",
    color="event_type"
)

st.plotly_chart(fig, use_container_width=True)


# ---------- FOOTER ----------
st.markdown("---")
st.caption(
    "Pipeline: generate_logs → ingest_and_clean → load_to_db → kpi_queries → streamlit_dashboard"
)