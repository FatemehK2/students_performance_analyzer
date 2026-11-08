import plotly.express as px
import streamlit as st

from utils.data_loader import SCORE_COLUMNS, load_data

st.set_page_config(page_title="Overview", page_icon="📈", layout="wide")

st.title("📈 Overview")

df = load_data()

# Summary statistics (count, mean, std, min, quartiles, max) for the score columns
st.subheader("Summary statistics")
st.dataframe(df[SCORE_COLUMNS + ["average_score"]].describe().round(1))

# User interaction: the chart changes depending on the selected score
st.subheader("Score distribution")

# Combine the three subject columns with the calculated average score column
# This creates a list of four column names
subject = st.selectbox("Choose a score to display", SCORE_COLUMNS + ["average_score"])

# Create a histogram to show how students' scores are distributed
fig = px.histogram(
    df, # The dataset used to creat the chart 
    x=subject, # the selected column is displayed on the x-axis
    nbins=20,  # aim for about 20 bars (Plotly may adjust to get clean bin edges)
    
    # Create a dynamic chart title based on the selected subject
    # replace() changes underscores into spaces
    title=f"Distribution of {subject.replace('_', ' ')}",
    
     # Change the displayed x-axis label to a more readable name
    labels={subject: "Score"},
)

# Add space between the bars
fig.update_layout(bargap=0.15)

# Display the Plotly chart in Streamlit
# width="stretch" makes the chart use the available page width
st.plotly_chart(fig, width="stretch")
