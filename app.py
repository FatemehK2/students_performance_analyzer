import streamlit as st

from utils.data_loader import load_data

# Must be the first Streamlit command in the script.
st.set_page_config(
    page_title="Students Performance Analyzer",
    page_icon="📊",
    layout="wide",  # use the full browser width
)

st.title("📊 Students Performance Analyzer")
st.write(
    "An interactive dashboard for exploring how students perform in math, "
    "reading and writing exams. Use the sidebar to switch between pages."
)

df = load_data()  # all data reading/cleaning lives in utils/data_loader.py

# Three equal columns for the summary cards
col1, col2, col3 = st.columns(3)
col1.metric("Number of students", len(df))
col2.metric("Average math score", round(df["math_score"].mean(), 1))
col3.metric("Average overall score", round(df["average_score"].mean(), 1))

st.subheader("Data preview")

# Copy the first 10 rows so the original df is not changed
preview = df.head(10).copy()
preview.index = preview.index + 1   # shift the row numbers so they start at 1
st.dataframe(preview)    # show the table       git