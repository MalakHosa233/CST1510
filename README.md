# Exploited Vulnerabilities Dashboard

A Streamlit web app for exploring and managing CISA's Known Exploited Vulnerabilities (KEV) catalogue, the list of software flaws that attackers are known to be using. Users register and log in, then search and sort the records, view a dashboard with filters and charts, add, edit and delete records, and ask an AI assistant questions about the data. It is aimed at security analysts and students.

**Data:** CISA's free public JSON feed, https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json (no API key needed). `fetch_data.py` downloads it and saves it as `DATA/raw.csv`.

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # download the data from the CISA feed
python load_data.py         # clean it and put it in the database
streamlit run main.py       # start the app
```

The database (`DATA/app.db`) is not stored on GitHub, so run the two scripts above once after downloading the project. Then register an account on the first page and log in.

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your own API key in it (get a free key at console.groq.com). Never upload `secrets.toml`. Without a key, the Ask AI page shows instructions and the rest of the app still works.

## Test it

Run this inside the project folder (it needs no internet and no API key):

```
python -m pytest
```

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | downloads the data from the CISA feed into `DATA/raw.csv` |
| `load_data.py` | cleans the data and copies it into the database |
| `main.py` | the login and register page |
| `pages/` | Data (search, sort), Dashboard (filters, charts), Manage (add, edit, delete), Ask AI |
| `app_model/` | the code: database, users, records, login state, AI |
| `tests/test_project.py` | automatic checks |
| `.streamlit/secrets.toml.example` | example of the private settings file |

## Data fields

`cve_id`, `vendor`, `product`, `vulnerability`, `date_added`, `description`, `required_action`, `due_date`, `ransomware_use` (Known or Unknown), `notes`, `cwes`.
