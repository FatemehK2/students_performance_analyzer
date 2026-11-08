from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "StudentsPerformance.csv"
SCORE_COLUMNS = ["math_score", "reading_score", "writing_score"]

def clean_column_names(df):
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace("/", "_", regex=False)
        .str.replace(" ", "_", regex=False)
    )
    return df

def load_data(path=DATA_PATH):
    df = pd.read_csv(path)
    df = clean_column_names(df)
    df["average_score"] = df[SCORE_COLUMNS].mean(axis=1).round(1)
    return df
    