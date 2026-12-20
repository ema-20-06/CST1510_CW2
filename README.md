# Global COVID-19 Data Explorer

This web app lets users view, search, and update global COVID-19 numbers, and ask an AI questions about the data. It is made for anyone who wants an easy way to compare COVID-19 stats across different countries.

**Data:** [disease.sh Open Disease Data API](https://disease.sh)

## Features

- **Safe login & visual CAPTCHA** – sign up and log in with `bcrypt` password protection, a 6-character image check, and locked pages for logged-out users
- **SQLite database** – add, view, edit, and delete country records safely
- **Data & Dashboard pages** – search countries, filter with sliders, download CSV files, and view charts and a world map
- **Ask AI page** – ask questions about the COVID-19 data in plain English using **Groq**
- **Automatic data download** – pulls and cleans the latest numbers from the `disease.sh` API

## Tech Stack

| Area | Tools |
|---|---|

| Web app | Streamlit |
| Database | SQLite (`sqlite3`) |
| Security | `bcrypt`, `Pillow` (CAPTCHA), Streamlit secrets |
| Data | `pandas`, `requests` |
| AI | Groq API (`openai` library) |

### Adding Your API Key

Your API key goes inside `.streamlit/secrets.toml`. **Never upload this file to GitHub.**

Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and paste your Groq key inside:

```toml
AI_API_KEY = "your-groq-key-here"
```

## How to Use It

1. **Register** a new account and **log in** by typing the letters shown in the CAPTCHA image.
2. Open **Data** to search, filter, sort, or download the table as a CSV file.
3. Open **Dashboard** to compare continents, view the Top 10 countries, and explore the world map.
4. Open **Manage** to add, edit, or delete rows in the database.
5. Open **Ask AI** to chat with the AI about the dataset.

## Running Tests

Run this command to check that logins, database updates, and AI summaries work properly:

```bash
python -m pytest
```
 ## Project Structure
CST1510_CW2/
├── .streamlit/
│   ├── config.toml              # Velvet green color theme
│   ├── secrets.toml             # Private API key (ignored by Git)
│   └── secrets.toml.example     # Template for API key setup
├── app_model/
│   ├── __init__.py              # Marks app_model as a Python package
│   ├── ai.py                    # Builds a data summary and talks to Groq AI
│   ├── db.py                    # Connects to the SQLite database
│   ├── records.py               # Adds, reads, edits, and deletes data rows
│   ├── schema.py                # Creates the database tables
│   ├── session.py               # Tracks who is logged in and adds sidebar logout
│   └── users.py                 # Handles sign-up, login, and password hashing
├── DATA/
│   ├── app.db                   # Local SQLite database (ignored by Git)
│   └── raw.csv                  # Downloaded COVID-19 dataset
├── pages/
│   ├── 1_Data.py                # Search, filter, sort, and download CSV
│   ├── 2_Dashboard.py           # Charts, summary numbers, and world map
│   ├── 3_Manage.py              # Add, edit, and delete database rows
│   └── 4_Ask_AI.py              # AI chat helper
├── tests/
│   └── test_project.py          # Automated tests
├── .gitignore                   # Keeps private files and .venv off GitHub
├── fetch_data.py                # Downloads COVID-19 data from the API
├── load_data.py                 # Moves raw.csv into the SQLite database
├── main.py                      # Home page (login, sign up, and CAPTCHA image)
├── README.md                    # Project guide
└── requirements.txt             # List of Python libraries needed

## Security

- Passwords are scrambled with **bcrypt** and a random salt before saving, so real passwords are never stored.
- Login requires solving a **visual CAPTCHA** image before opening the app.
- All database queries use `?` placeholders to block SQL injection attacks.
- Secret API keys live in `.streamlit/secrets.toml`, which Git ignores.
- Every page checks `st.session_state` and blocks anyone who is not logged in.

## Author

**Neema Umukundwa** · M01107449 · [GitHub](https://github.com/your-username)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** [disease.sh Open Disease Data API](https://disease.sh/v3/covid-19/countries)
- **Libraries:** [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/), [Pillow](https://python-pillow.org/), [OpenAI Python SDK](https://github.com/openai/openai-python)
- **Generative AI:** Used Google Gemini to help fix setup errors, to guide me in building the CAPTCHA check, and organizing documentation.

