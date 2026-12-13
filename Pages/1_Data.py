"""
pages/1_Data.py - search and sort the records.
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records, search_records
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Data")

conn = connect_database()
everything = get_all_records(conn)
if everything.empty:
    conn.close()
    st.info("The database is empty. Run `python fetch_data.py` and then `python load_data.py`.")
    st.stop()

columns = [name for name in everything.columns if name != "row_id"]
left, middle, right = st.columns([2, 3, 2])
search_column = left.selectbox("Search in", columns, index=columns.index("vendor") if "vendor" in columns else 0)
search_text = middle.text_input("Search for")
sort_column = right.selectbox("Sort by", columns, index=columns.index("date_added") if "date_added" in columns else 0)
newest_first = st.checkbox("Largest / newest first", value=True)

table = search_records(conn, search_column, search_text) if search_text else everything
conn.close()

table = table.sort_values(sort_column, ascending=not newest_first)
st.caption(f"Showing {len(table)} of {len(everything)} records")
st.dataframe(table, hide_index=True)
