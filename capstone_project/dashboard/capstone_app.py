import streamlit as st
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from src.data_load_validation import load_data, validate_data, issue_count

df = load_data()
select_domain = st.selectbox("Domain",sorted(df["domain"].unique()))
filtered = df[df["domain"] == select_domain]

st.subheader("Average Issues for Each Domain")
counts = filtered.groupby("domain")["issue_count"].mean().dropna()
st.bar_chart(counts)