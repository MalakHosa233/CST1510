"""
records.py - Create, Read, Update, Delete (CRUD) for the `records` table.

Values always go in as ? placeholders. A column name cannot be a placeholder,
so every function that takes a column name checks it against the table's real
columns first.
"""

import pandas as pd

TABLE = "records"


def get_columns(conn):
    """The real column names of the records table (empty list if it does not exist)."""
    return [row[1] for row in conn.execute(f"PRAGMA table_info({TABLE})")]


def _safe_column(conn, column):
    """Return the column name quoted for SQL, or raise ValueError if it is unknown."""
    if column not in get_columns(conn):
        raise ValueError(f"Unknown column: {column}")
    return '"' + column.replace('"', '""') + '"'


def get_all_records(conn):
    """All rows as a DataFrame, with SQLite's row number as the `row_id` column."""
    if not get_columns(conn):
        return pd.DataFrame()
    return pd.read_sql_query(f"SELECT rowid AS row_id, * FROM {TABLE}", conn)


def count_records(conn):
    return conn.execute(f"SELECT COUNT(*) FROM {TABLE}").fetchone()[0]


def search_records(conn, column, text):
    """Rows where `column` contains `text` (upper/lower case ignored)."""
    quoted = _safe_column(conn, column)
    return pd.read_sql_query(
        f"SELECT rowid AS row_id, * FROM {TABLE} WHERE {quoted} LIKE ?",
        conn,
        params=(f"%{text}%",),
    )


def add_record(conn, values):
    """Create: insert one row from a dictionary {column: value}."""
    if not values:
        raise ValueError("Nothing to add.")
    quoted = [_safe_column(conn, column) for column in values]
    placeholders = ", ".join("?" for _ in values)
    cursor = conn.execute(
        f"INSERT INTO {TABLE} ({', '.join(quoted)}) VALUES ({placeholders})",
        list(values.values()),
    )
    conn.commit()
    return cursor.lastrowid


def update_record(conn, row_id, column, value):
    """Update: change one value in one row. Returns how many rows changed (0 or 1)."""
    quoted = _safe_column(conn, column)
    cursor = conn.execute(f"UPDATE {TABLE} SET {quoted} = ? WHERE rowid = ?", (value, row_id))
    conn.commit()
    return cursor.rowcount


def delete_record(conn, row_id):
    """Delete: remove one row. Returns how many rows were removed (0 or 1)."""
    cursor = conn.execute(f"DELETE FROM {TABLE} WHERE rowid = ?", (row_id,))
    conn.commit()
    return cursor.rowcount
