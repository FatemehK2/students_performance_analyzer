from pathlib import Path

import pandas as pd
import streamlit as st

 # Path to the CSV. __file__ is this file's location, so we go up two folders
# (utils -> project root) and then into data/. Works on Windows, Mac and Linux.
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "StudentsPerformance.csv"

# Defined once so every function uses the same column names (avoids typos).
SCORE_COLUMNS = ["math_score", "reading_score", "writing_score"]

def clean_column_names(df):
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace("/", "_", regex=False)
        .str.replace(" ", "_", regex=False)
    )
    return df

@st.cache_data  # Remmeber the result: the CSV is read only once, not on every rerun
def load_data(path=DATA_PATH):
    df = pd.read_csv(path)
    df = clean_column_names(df)
    # axis=1 means "calculate across each row" (one student's three scores)
    df["average_score"] = df[SCORE_COLUMNS].mean(axis=1).round(1)
    return df
    