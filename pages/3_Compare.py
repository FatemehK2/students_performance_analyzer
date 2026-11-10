import plotly.express as px
import streamlit as st

from utils.data_loader import SCORE_COLUMNS, load_data

st.set_page_config(page_title="Compare", page_icon="⚖️", layout="wide")

st.title("⚖️ Compare groups")

df = load_data()

# Columns that split students into categories (groups)
GROUP_COLUMNS = [
    "gender",
    "race_ethnicity",
    "parental_level_of_education",
    "lunch",
    "test_preparation_course",
]

# format_func only changes how the option looks, the value stays "gender" etc.
group_by = st.selectbox(
    "Compare students by",
    GROUP_COLUMNS,
    format_func=lambda name: name.replace("_", " ").title(),
)

# ---------- Average score per group ----------
# groupby splits the students into groups, [columns].mean() averages each group.
# reset_index turns the group names from the index back into a normal column.
means = (
    df.groupby(group_by)[SCORE_COLUMNS + ["average_score"]]
    .mean()
    .round(1)
    .reset_index()
)

# ---------- Key numbers ----------
# idxmax gives the row label of the biggest value, .loc picks that row
best = means.loc[means["average_score"].idxmax()]
worst = means.loc[means["average_score"].idxmin()]
gap = round(best["average_score"] - worst["average_score"], 1)

col1, col2, col3 = st.columns(3)
col1.metric("Highest average group", best[group_by], f"{best['average_score']}")
col2.metric("Lowest average group", worst[group_by], f"{worst['average_score']}")
col3.metric("Gap between them", gap)

# ---------- Grouped bar chart ----------
st.subheader("Average scores by group")

# melt turns the three score columns into rows (long format),
# because Plotly needs one column for the subject to color the bars
long_means = means.melt(
    id_vars=group_by,
    value_vars=SCORE_COLUMNS,
    var_name="subject",
    value_name="mean_score",
)

fig_bar = px.bar(
    long_means,
    x=group_by,
    y="mean_score",
    color="subject",
    barmode="group",  # bars side by side instead of stacked
    labels={"mean_score": "Average score"},
)
st.plotly_chart(fig_bar, width="stretch")

# ---------- Table ----------
st.subheader("Table of averages")
st.dataframe(means, hide_index=True)
