"""
pages/1_Data.py - Week 11/12: look at the data, search, filter, sort, and export.
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login

st.set_page_config(page_title="Data Explorer", page_icon="🌍", layout="wide")
require_login()

st.title("🌍 Global COVID-19 Data Explorer")
conn = connect_database()

try:
    df = get_all_records(conn)
except Exception:
    st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    st.stop()

# Search & Range Filter
left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Contains", placeholder="Type a country or continent...")
if search_text:
    df = search_records(conn, search_column, search_text)

if not df.empty and "cases" in df.columns:
    low, high = float(df["cases"].min()), float(df["cases"].max())
    if low < high:
        chosen = st.slider("Cases range", low, high, (low, high))
        df = df[df["cases"].between(*chosen)]

# Sort controls
col_sort, col_order = st.columns([3, 1])
sort_column = col_sort.selectbox("Sort by", df.columns)
largest_first = col_order.checkbox("Largest first", value=True)
df = df.sort_values(sort_column, ascending=not largest_first)

# Quick KPI cards for the filtered view
if not df.empty and "cases" in df.columns and "deaths" in df.columns:
    m1, m2, m3 = st.columns(3)
    m1.metric("Matching Countries", len(df))
    m2.metric("Total Cases (Filtered)", f"{int(df['cases'].sum()):,}")
    m3.metric("Total Deaths (Filtered)", f"{int(df['deaths'].sum()):,}")

st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
st.dataframe(df, hide_index=True, use_container_width=True)

# Download button for filtered results
csv_bytes = df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="⬇️ Download Filtered Data (CSV)",
    data=csv_bytes,
    file_name="filtered_covid_data.csv",
    mime="text/csv",
)

conn.close()
