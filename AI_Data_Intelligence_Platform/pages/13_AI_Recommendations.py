import streamlit as st
import pandas as pd

from recommendation_engine import (
    generate_recommendations
)

st.title("AI Recommendation Engine")

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")

    st.write(df.head())

    if st.button("Generate AI Recommendations"):

        recommendations = (
            generate_recommendations(df)
        )

        st.subheader(
            "AI Recommendations"
        )

        for rec in recommendations:

            st.success(rec)