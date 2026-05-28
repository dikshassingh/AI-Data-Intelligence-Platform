import streamlit as st
import pandas as pd

from drift_detector import (
    detect_drift
)

st.title("AI Data Drift Detection")

old_file = st.file_uploader(
    "Upload Old Dataset",
    type=["csv"],
    key="old"
)

new_file = st.file_uploader(
    "Upload New Dataset",
    type=["csv"],
    key="new"
)

if old_file and new_file:

    old_df = pd.read_csv(old_file)

    new_df = pd.read_csv(new_file)

    st.subheader("Old Dataset")

    st.write(old_df.head())

    st.subheader("New Dataset")

    st.write(new_df.head())

    if st.button("Detect Data Drift"):

        results = detect_drift(
            old_df,
            new_df
        )

        st.subheader(
            "Drift Detection Results"
        )

        for column, result in results.items():

            st.write(f"### {column}")

            st.write(result)
    