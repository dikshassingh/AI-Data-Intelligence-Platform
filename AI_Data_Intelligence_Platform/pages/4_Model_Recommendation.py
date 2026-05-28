import streamlit as st
import pandas as pd

from model_recommender import (
    recommend_model
)

st.title("ML Model Recommendation")

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    model = recommend_model(df)

    st.success(model)