<div align="center">

# Exploited Vulnerabilities Dashboard

**A Streamlit app that lets security analysts and students explore, chart and manage CISA's list of software flaws that attackers are known to exploit.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Demo Video](https://link-to-video) · [Live App](https://your-app.streamlit.app)

<img src="docs/screenshot-dashboard.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

Security teams need to know which software flaws are being used in real attacks, so they can fix the most dangerous ones first. This app turns CISA's Known Exploited Vulnerabilities (KEV) catalogue into a searchable dashboard that shows which vendors have the most exploited flaws and which flaws are linked to ransomware. It is aimed at security analysts and cyber security students. The data comes from CISA's free public JSON feed (see Acknowledgements).

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – full CRUD using parameterised queries
- **Data page** – search and sort the records
- **Dashboard page** – filters, key numbers and charts built with Streamlit
- **Manage page** – add, edit and delete records
- **AI chat page** – ask questions about the data using the **Groq API**
- **External data** – downloaded from the **CISA JSON feed** and loaded into the database by two scripts
- **Tests** – automatic pytest checks that need no internet and no API key

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11+ |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI | Groq API (through the `openai` library) |
| Testing | pytest |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/MalakHosa233/CST1510.git
cd CST1510
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

The database file (`DATA/app.db`) is not stored on GitHub, so run the two data scripts once after cloning.

### Configuration

The AI page needs an API key. Get a free one at [console.groq.com](https://console.groq.com) and store it in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
AI_API_KEY = "your-key-here"
```

Without a key, the Ask AI page shows setup instructions and the rest of the app still works.

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to search and sort the records.
3. Open the **Dashboard** page to filter the data and see the charts.
4. Open the **Manage** page to add, edit or delete records.
5. Open the **Ask AI** page to ask questions about the data.

<img src="docs/screenshot-login.png" alt="Login page" width="400"> <img src="docs/screenshot-chat.png" alt="Ask AI page" width="400">

## Testing

Run this inside the project folder. It needs no internet and no API key.

```bash
python -m pytest
```

## Project Structure

```text
CST1510/
├── main.py                  # Streamlit entry point (login / register)
├── pages/
│   ├── 1_Data.py            # Search and sort the records
│   ├── 2_Dashboard.py       # Filters, key numbers and charts
│   ├── 3_Manage.py          # Add, edit and delete records
│   └── 4_Ask_AI.py          # AI chat assistant
├── app_model/
│   ├── db.py                # Database connection
│   ├── schema.py            # Table definitions
│   ├── users.py             # User registration and login
│   ├── records.py           # CRUD functions for records
│   ├── session.py           # require_login() for the pages
│   └── ai.py                # AI helper (data summary and API call)
├── tests/
│   └── test_project.py      # pytest tests
├── DATA/                    # Raw data and SQLite file (app.db not committed)
├── fetch_data.py            # Downloads data from the CISA feed
├── load_data.py             # Cleans data and loads it into SQLite
├── .streamlit/
│   └── secrets.toml         # API key (not committed)
├── requirements.txt
├── .gitignore
└── README.md
```

The `Lab_*` folders in the repository hold my weekly lab work.

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection, and column names are checked against the table's real columns.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages call `require_login()`, which checks `st.session_state` and stops logged-out users.

## Deployment (optional)

The app is deployed on **Streamlit Community Cloud**. To deploy your own copy:

1. Push the repository to GitHub.
2. Create a new app at [share.streamlit.io](https://share.streamlit.io) and select `main.py`.
3. Paste the contents of `secrets.toml` under *Settings → Secrets*.

The online copy starts with an empty database because `app.db` is not stored on GitHub.

## Author

**Malak Hosa** · M01117594 · [GitHub](https://github.com/MalakHosa233)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), US Cybersecurity and Infrastructure Security Agency
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html), [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/), [openai](https://pypi.org/project/openai/), [pytest](https://docs.pytest.org/)
- **Generative AI:** Claude (by Anthropic) helped me write and explain the code, the report and this README. I reviewed everything and can explain each file. The Ask AI page itself uses the Groq API.
