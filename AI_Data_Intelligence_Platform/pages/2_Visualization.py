import streamlit as st
import pandas as pd

from visualizer import (
    show_missing_chart,
    show_heatmap
)

st.title("Visualization Dashboard")

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.write(df.head())

    st.subheader("Missing Values Chart")
    show_missing_chart(df)

    st.subheader("Correlation Heatmap")
    show_heatmap(df)