"""
main.py - the front page: log in or register.

Start the app with:  streamlit run main.py
"""

import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import log_in, log_out
from app_model.users import login_user, register_user

st.set_page_config(page_title="Exploited Vulnerabilities Dashboard")

st.title("Exploited Vulnerabilities Dashboard")
st.write("Explore CISA's catalogue of vulnerabilities that attackers are known to exploit.")

conn = connect_database()
create_user_table(conn)

if st.session_state.get("logged_in"):
    st.success(f"Welcome, {st.session_state['username']}!")
    st.write("Use the menu on the left: **Data**, **Dashboard**, **Manage** and **Ask AI**.")
    if st.button("Log out"):
        log_out()
        st.rerun()
else:
    login_tab, register_tab = st.tabs(["Log in", "Register"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")
        if submitted:
            ok, message = login_user(conn, username, password)
            if ok:
                log_in(username.strip())
                st.rerun()
            else:
                st.error(message)

    with register_tab:
        with st.form("register_form"):
            new_username = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password (at least 8 characters)", type="password")
            repeat = st.text_input("Repeat the password", type="password")
            created = st.form_submit_button("Create account")
        if created:
            if new_password != repeat:
                st.error("The two passwords do not match.")
            else:
                ok, message = register_user(conn, new_username, new_password)
                (st.success if ok else st.error)(message)

conn.close()
