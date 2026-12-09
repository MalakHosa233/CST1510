"""
db.py - the one place that opens the SQLite database.
"""

import sqlite3
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_DIR / "DATA" / "app.db"


def connect_database(path=DB_PATH):
    """Open (or create) the database file and return a connection.

    The path is a parameter so the tests can use a temporary database
    instead of the real one.
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(path)
