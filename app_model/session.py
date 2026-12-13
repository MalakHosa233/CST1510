"""
session.py - remember who is logged in, and guard the pages.

Streamlit reruns the whole script on every click, so the login has to live in
st.session_state, which keeps its values between reruns.
"""

import streamlit as st


def log_in(username):
    st.session_state["logged_in"] = True
    st.session_state["username"] = username


def log_out():
    for key in ("logged_in", "username", "chat"):
        st.session_state.pop(key, None)


def require_login():
    """Call this at the top of every page. Logged-out users see a message and the page stops."""
    if not st.session_state.get("logged_in"):
        st.warning("Please log in first.")
        try:
            st.page_link("main.py", label="Go to the login page")
        except Exception:                      # e.g. when a page is run on its own
            st.write("Use the menu on the left to open the login page.")
        st.stop()

    with st.sidebar:
        st.write(f"Logged in as **{st.session_state['username']}**")
        if st.button("Log out"):
            log_out()
            st.rerun()
