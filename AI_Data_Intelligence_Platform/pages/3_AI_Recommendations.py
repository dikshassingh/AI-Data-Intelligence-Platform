import streamlit as st
import pandas as pd

from ai_recommender import (
    ai_recommendations
)

st.title("AI Cleaning Recommendations")

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    ai_recommendations(df)