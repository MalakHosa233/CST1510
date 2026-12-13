"""
pages/3_Manage.py - add, edit and delete records.
"""

from datetime import date

import streamlit as st

from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_all_records, update_record
from app_model.session import require_login

st.set_page_config(page_title="Manage", layout="wide")
require_login()

st.title("Manage records")

conn = connect_database()
df = get_all_records(conn)
if df.empty:
    conn.close()
    st.info("The database is empty. Run `python fetch_data.py` and then `python load_data.py`.")
    st.stop()

columns = [name for name in df.columns if name != "row_id"]
add_tab, edit_tab, delete_tab = st.tabs(["Add", "Edit", "Delete"])

# ---- Create ---------------------------------------------------------------------
with add_tab:
    with st.form("add_form", clear_on_submit=True):
        values = {}
        for name in columns:
            if name == "date_added":
                values[name] = str(st.date_input("date_added", value=date.today()))
            elif name == "ransomware_use":
                values[name] = st.selectbox("ransomware_use", ["Unknown", "Known"])
            else:
                values[name] = st.text_input(name)
        added = st.form_submit_button("Add record")
    if added:
        if not values["cve_id"].strip() or not values["vendor"].strip():
            st.error("Please fill in at least cve_id and vendor.")
        else:
            row_id = add_record(conn, {name: value.strip() for name, value in values.items()})
            st.success(f"Record added (row {row_id}).")

# ---- Update ---------------------------------------------------------------------
with edit_tab:
    edit_id = st.number_input("Row id to edit", min_value=1, step=1, key="edit_id")
    current = df[df["row_id"] == edit_id]
    if current.empty:
        st.info("There is no record with that row id.")
    else:
        st.dataframe(current, hide_index=True)
        column = st.selectbox("Column to change", columns)
        new_value = st.text_input("New value")
        if st.button("Update record"):
            update_record(conn, int(edit_id), column, new_value.strip())
            st.success("Record updated.")

# ---- Delete ---------------------------------------------------------------------
with delete_tab:
    delete_id = st.number_input("Row id to delete", min_value=1, step=1, key="delete_id")
    doomed = df[df["row_id"] == delete_id]
    if doomed.empty:
        st.info("There is no record with that row id.")
    else:
        st.dataframe(doomed, hide_index=True)
        sure = st.checkbox("Yes, delete this record")
        if st.button("Delete record"):
            if sure:
                delete_record(conn, int(delete_id))
                st.success("Record deleted.")
            else:
                st.warning("Tick the box to confirm first.")

conn.close()
