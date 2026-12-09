# Cyber Incident Dashboard

A Streamlit web app for exploring and managing cyber security incident data. Users register and log in, then search and sort the records, view charts, add, edit and delete records, and ask an AI assistant questions about the data. It is aimed at security analysts and students.

**Data:** downloaded from a public web API by `fetch_data.py` (the exact URL is in that file) and saved as `DATA/raw.csv`.

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
```

The database (`DATA/app.db`) is not stored on GitHub, so run the two scripts above once after downloading the project.

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your own API key in it (get a free key at console.groq.com). Never upload `secrets.toml`. Without a key, the Ask AI page shows instructions and the rest of the app still works.

## Test it

Run this inside the project folder (it needs no internet and no API key):

```
python -m pytest
```

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API |
| `load_data.py` | cleans the data and copies it into the database |
| `main.py` | the login and register page |
| `pages/` | Data (search, sort), Dashboard (filters, charts), Manage (add, edit, delete), Ask AI |
| `app_model/` | the code: database, users, data, login state, AI |
| `tests/test_project.py` | automatic checks |
| `.streamlit/secrets.toml.example` | example of the private settings file |
