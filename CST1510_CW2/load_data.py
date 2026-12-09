"""
load_data.py - clean DATA/raw.csv and copy it into the SQLite database.

Run:  python load_data.py
Running it again replaces the records table with a fresh copy.
User accounts are not touched.
"""

import sys
from pathlib import Path

import pandas as pd

from app_model.db import DB_PATH, connect_database
from app_model.schema import create_user_table

RAW_CSV = Path(__file__).resolve().parent / "DATA" / "raw.csv"


def clean_data(df):
    """Tidy the raw table. Returns a new, cleaned DataFrame."""
    df = df.copy()

    # 1. tidy the column names: lower case, no spaces
    df.columns = [name.strip().lower().replace(" ", "_") for name in df.columns]

    # 2. strip extra spaces from every text value
    for column in df.columns:
        df[column] = df[column].astype(str).str.strip()

    # 3. dates: an invalid date becomes missing (NaT) instead of crashing
    for column in ("date_added", "due_date"):
        if column in df.columns:
            df[column] = pd.to_datetime(df[column], errors="coerce").dt.strftime("%Y-%m-%d")

    # 4. drop rows we cannot use, and duplicate CVEs
    df = df[(df["cve_id"] != "") & df["date_added"].notna()]
    df = df.drop_duplicates(subset="cve_id")

    # 5. missing values: a clear label, or an empty string
    df["ransomware_use"] = df["ransomware_use"].replace("", "Unknown")
    return df.fillna("").reset_index(drop=True)


def main():
    if not RAW_CSV.exists():
        print("DATA/raw.csv not found. Run  python fetch_data.py  first.")
        sys.exit(1)

    raw = pd.read_csv(RAW_CSV, dtype=str, keep_default_na=False)
    df = clean_data(raw)

    conn = connect_database()
    create_user_table(conn)                                   # make sure the users table exists
    df.to_sql("records", conn, if_exists="replace", index=False)
    conn.commit()
    conn.close()
    print(f"Loaded {len(df)} of {len(raw)} rows into {DB_PATH}")


if __name__ == "__main__":
    main()
