"""
users.py - register and log in users. Passwords are hashed with bcrypt.
"""

import sqlite3

import bcrypt

MIN_PASSWORD_LENGTH = 8
MAX_PASSWORD_BYTES = 72          # bcrypt cannot use more than 72 bytes


def get_user(conn, username):
    """Return (id, username, password_hash) or None. The match ignores upper/lower case."""
    return conn.execute(
        "SELECT id, username, password_hash FROM users WHERE username = ?",
        (username,),
    ).fetchone()


def register_user(conn, username, password):
    """Create an account. Returns (True/False, message)."""
    username = username.strip()
    if not username:
        return False, "Please enter a username."
    if len(password) < MIN_PASSWORD_LENGTH:
        return False, f"The password must be at least {MIN_PASSWORD_LENGTH} characters."
    if len(password.encode("utf-8")) > MAX_PASSWORD_BYTES:
        return False, "The password is too long."
    if get_user(conn, username):
        return False, "That username is already taken."

    password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
    try:
        conn.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, password_hash),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        return False, "That username is already taken."
    return True, "Account created. You can log in now."


def login_user(conn, username, password):
    """Check a username and password. Returns (True/False, message)."""
    message = "Wrong username or password."       # same message for both, so attackers learn nothing
    user = get_user(conn, username.strip())
    if user is None or len(password.encode("utf-8")) > MAX_PASSWORD_BYTES:
        return False, message
    if bcrypt.checkpw(password.encode("utf-8"), user[2].encode("utf-8")):
        return True, "Logged in."
    return False, message
