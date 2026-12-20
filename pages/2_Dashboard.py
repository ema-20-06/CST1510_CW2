"""
pages/2_Dashboard.py - Week 11/12: numbers, charts, and world map.
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")
require_login()

st.title("📊 COVID-19 Analytics Dashboard")
conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# Sidebar filters
text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes("number").columns if c not in ("row_id", "latitude", "longitude")]

category = st.sidebar.selectbox("Group by (text column)", text_columns, index=text_columns.index("continent") if "continent" in text_columns else 0)
value = st.sidebar.selectbox("Measure (number column)", number_columns, index=number_columns.index("cases") if "cases" in number_columns else 0)

choices = sorted(df[category].dropna().unique())
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
df = df[df[category].isin(chosen)].dropna(subset=[value])

if df.empty:
    st.warning("No rows match those filters.")
    st.stop()

# Headline numbers with comma formatting
c1, c2, c3 = st.columns(3)
c1.metric("Countries / Rows", f"{len(df):,}")
c2.metric(f"Average {value}", f"{df[value].mean():,.0f}")
c3.metric(f"Highest {value}", f"{df[value].max():,.0f}")

# Two main charts
left, right = st.columns(2)
left.subheader(f"Count per {category}")
left.bar_chart(df[category].value_counts())

right.subheader(f"Average {value} per {category}")
right.bar_chart(df.groupby(category)[value].mean())

# Top 10 comparison chart
if "country" in df.columns:
    st.subheader(f"🏆 Top 10 Countries by {value}")
    top10 = df.nlargest(10, value).set_index("country")[value]
    st.bar_chart(top10)

# Interactive World Map (uses latitude & longitude columns automatically)
if "latitude" in df.columns and "longitude" in df.columns:
    st.subheader("🗺️ Geographic Distribution")
    map_df = df[["latitude", "longitude"]].dropna()
    st.map(map_df)

