import streamlit as st
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

conn = connect_database()
df = get_all_records(conn)
conn.close()

st.title("Dashboard")
st.subheader("Incidents by category")
st.bar_chart(df["category"].value_counts())
