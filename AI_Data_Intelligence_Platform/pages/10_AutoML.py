import streamlit as st
import pandas as pd

from automl import run_automl

st.title("AI AutoML System")

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")

    st.write(df.head())

    # Numeric columns only
    numeric_columns = df.select_dtypes(
        include=['number']
    ).columns.tolist()

    if numeric_columns:

        target_column = st.selectbox(
            "Select Target Column",
            numeric_columns
        )

        if st.button("Run AutoML"):

            results = run_automl(
                df,
                target_column
            )

            st.subheader(
                "Model Performance"
            )

            for model, score in results.items():

                st.write(
                    f"{model}: {score:.4f}"
                )

    else:

        st.warning(
            "No numeric columns found."
        )