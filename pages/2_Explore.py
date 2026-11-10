import plotly.express as px
import streamlit as st

from utils.data_loader import SCORE_COLUMNS, load_data

st.set_page_config(page_title="Explore", page_icon="🔍", layout="wide")

st.title("🔍 Explore")

df = load_data()

# ---------- Sidebar filters ----------
st.sidebar.header("Filters")

# sorted(unique values) gives every category once, in alphabetical order
gender_options = sorted(df["gender"].unique())
prep_options = sorted(df["test_preparation_course"].unique())

# multiselect returns a list of the chosen values (all selected by default)
genders = st.sidebar.multiselect("Gender", gender_options, default=gender_options)
prep = st.sidebar.multiselect("Test preparation course", prep_options, default=prep_options)

# a slider with a tuple as value gives a range: (minimum, maximum)
min_avg, max_avg = st.sidebar.slider("Average score range", 0, 100, (0, 100))

# ---------- Filtering ----------
# Each condition creates a True/False value per student; & keeps only
# the students for whom ALL conditions are True.
filtered = df[
    df["gender"].isin(genders)
    & df["test_preparation_course"].isin(prep)
    & df["average_score"].between(min_avg, max_avg)
]

# If the filters remove everyone, show a message and stop the script here
if filtered.empty:
    st.warning("No students match the selected filters. Try widening them.")
    st.stop()

# ---------- Summary of the filtered data ----------
col1, col2 = st.columns(2)
col1.metric("Students matching filters", len(filtered))
col2.metric("Average score", round(filtered["average_score"].mean(), 1))

# ---------- Scatter plot ----------
st.subheader("Compare two scores")

# Two side-by-side columns for the two dropdowns
col_x, col_y = st.columns(2) 
x_score = col_x.selectbox("X axis", SCORE_COLUMNS, index=0) # index = which option is selected first
y_score = col_y.selectbox("Y axis", SCORE_COLUMNS, index=1)

fig = px.scatter(
    filtered,
    x=x_score,
    y=y_score,
    color="gender",  # one color per gender
    hover_data=["parental_level_of_education", "test_preparation_course"],
    title=f"{x_score.replace('_', ' ')} vs {y_score.replace('_', ' ')}",
)
st.plotly_chart(fig, width="stretch")

# ---------- Filtered table ----------
st.subheader("Filtered data")
st.dataframe(filtered, hide_index=True) # hide_index: row numbers add no information here
