import streamlit as st
import pandas as pd
import sqlite3


st.set_page_config(page_title="EEG Dashboard", layout="wide")

st.title("EEG Data Pipeline Dashboard")

conn = sqlite3.connect("data/processed/eeg_features.db")
df = pd.read_sql("SELECT * FROM eeg_features", conn)
conn.close()

st.subheader("Dataset Preview")
st.dataframe(df.head(20))

st.subheader("Dataset Info")
st.write("Number of rows:", len(df))
st.write("Columns:", list(df.columns))

st.subheader("Mean Signal Over Windows")
st.line_chart(df.set_index("window")["mean_signal"])

st.subheader("Std Signal Over Windows")
st.line_chart(df.set_index("window")["std_signal"])