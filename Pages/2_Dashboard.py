"""
pages/2_Dashboard.py - filters, key numbers and charts.
"""

import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("Dashboard")

conn = connect_database()
df = get_all_records(conn)
conn.close()
if df.empty:
    st.info("The database is empty. Run `python fetch_data.py` and then `python load_data.py`.")
    st.stop()

df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

# ---- filters (sidebar) ----------------------------------------------------------
st.sidebar.header("Filters")
vendors = st.sidebar.multiselect("Vendor", sorted(df["vendor"].unique()))
ransomware = st.sidebar.selectbox("Used in ransomware campaigns?", ["All"] + sorted(df["ransomware_use"].unique()))
first_day, last_day = df["date_added"].min().date(), df["date_added"].max().date()
dates = st.sidebar.date_input("Date added", (first_day, last_day), min_value=first_day, max_value=last_day)

if vendors:
    df = df[df["vendor"].isin(vendors)]
if ransomware != "All":
    df = df[df["ransomware_use"] == ransomware]
if isinstance(dates, (tuple, list)) and len(dates) == 2:
    df = df[(df["date_added"].dt.date >= dates[0]) & (df["date_added"].dt.date <= dates[1])]

if df.empty:
    st.warning("No records match these filters.")
    st.stop()

# ---- key numbers ----------------------------------------------------------------
one, two, three = st.columns(3)
one.metric("Vulnerabilities", len(df))
two.metric("Vendors", df["vendor"].nunique())
three.metric("Known ransomware use", int((df["ransomware_use"] == "Known").sum()))

# ---- charts ---------------------------------------------------------------------
st.subheader("Vendors with the most known exploited vulnerabilities")
st.bar_chart(df["vendor"].value_counts().head(10))

st.subheader("Vulnerabilities added per month")
per_month = df.groupby(df["date_added"].dt.to_period("M").dt.to_timestamp()).size()
st.line_chart(per_month)

st.subheader("Known use in ransomware campaigns")
st.bar_chart(df["ransomware_use"].value_counts())
