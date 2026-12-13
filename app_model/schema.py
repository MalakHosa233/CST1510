"""
schema.py - CREATE TABLE statements.

The `records` table is created by load_data.py from the cleaned CSV,
so only the users table is defined here.
"""


def create_user_table(conn):
    """Create the users table if it does not exist yet."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            username      TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL
        )
        """
    )
    conn.commit()
