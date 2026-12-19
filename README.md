# Global COVID-19 Data Explorer

This web app lets users view, search, and update global COVID-19 numbers, and ask an AI questions about the data. It is made for anyone who wants an easy way to compare COVID-19 stats across different countries.

**Data:** [disease.sh Open Disease Data API](https://disease.sh)

## Run it

```bash
python -m pip install -r requirements.txt
python fetch_data.py      # get the data from the API
python load_data.py       # put it in the database
streamlit run main.py     # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your real key in it (never upload that file).

## What is in it

| File | Job |
| --- | --- |
| `fetch_data.py` | gets the data from the API |
| `load_data.py` | copies it into the database |
| `main.py`, `pages/` | the Streamlit app |
| `app_model/` | the code: database, users, data, login state, AI |
