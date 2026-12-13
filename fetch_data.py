"""
fetch_data.py - download the CISA Known Exploited Vulnerabilities (KEV) catalogue
and save it as DATA/raw.csv.

The catalogue lists vulnerabilities that attackers are known to be exploiting.
It is a free public JSON feed and needs no API key.

Run:  python fetch_data.py
"""

import sys
from pathlib import Path

import pandas as pd
import requests

URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
RAW_CSV = Path(__file__).resolve().parent / "DATA" / "raw.csv"

# feed field name -> the column name used in this project
FIELDS = {
    "cveID": "cve_id",
    "vendorProject": "vendor",
    "product": "product",
    "vulnerabilityName": "vulnerability",
    "dateAdded": "date_added",
    "shortDescription": "description",
    "requiredAction": "required_action",
    "dueDate": "due_date",
    "knownRansomwareCampaignUse": "ransomware_use",
    "notes": "notes",
    "cwes": "cwes",
}


def entries_to_dataframe(data):
    """Turn the feed's JSON (a dictionary with a 'vulnerabilities' list) into one flat table."""
    rows = []
    for item in data.get("vulnerabilities", []):
        row = {new: item.get(old, "") for old, new in FIELDS.items()}
        row["cwes"] = "; ".join(item.get("cwes") or [])      # a list becomes one text value
        rows.append(row)
    return pd.DataFrame(rows, columns=list(FIELDS.values()))


def fetch_data():
    response = requests.get(URL, timeout=30, headers={"User-Agent": "CST1510-student-project"})
    response.raise_for_status()
    return entries_to_dataframe(response.json())


def main():
    try:
        df = fetch_data()
    except requests.RequestException as error:
        print(f"Could not download the data: {error}")
        sys.exit(1)
    RAW_CSV.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(RAW_CSV, index=False)
    print(f"Saved {len(df)} rows to {RAW_CSV}")


if __name__ == "__main__":
    main()
