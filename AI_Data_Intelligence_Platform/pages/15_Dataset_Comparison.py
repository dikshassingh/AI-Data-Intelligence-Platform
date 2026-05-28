import streamlit as st
import pandas as pd

from dataset_compare import (
    compare_datasets
)

st.title("AI Dataset Comparison")

file1 = st.file_uploader(
    "Upload Dataset 1",
    type=["csv"],
    key="file1"
)

file2 = st.file_uploader(
    "Upload Dataset 2",
    type=["csv"],
    key="file2"
)

if file1 and file2:

    df1 = pd.read_csv(file1)

    df2 = pd.read_csv(file2)

    st.subheader("Dataset 1")

    st.write(df1.head())

    st.subheader("Dataset 2")

    st.write(df2.head())

    if st.button("Compare Datasets"):

        results = compare_datasets(
            df1,
            df2
        )

        st.subheader(
            "Comparison Results"
        )

        for key, value in results.items():

            st.write(
                f"### {key}"
            )

            st.write(value)