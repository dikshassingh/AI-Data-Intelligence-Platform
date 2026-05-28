import streamlit as st
import pandas as pd

from database import (
    save_upload_history
)

from cleaner import clean_data
from quality import calculate_quality

from report_generator import (
    generate_report
)
   

st.title("Data Cleaning Module")

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)


if uploaded_file is not None:

    # Load dataset
    df = pd.read_csv(uploaded_file)

    # Save upload info
    rows, cols = df.shape

    save_upload_history(
        uploaded_file.name,
        rows,
        cols
    )


    # Show dataset
    st.subheader("Original Dataset")

    st.write(df.head())
    # Calculate quality scores

    scores = calculate_quality(df)

    st.subheader("Data Quality Scores")

    st.write(
        f"Completeness: "
        f"{scores['completeness']:.2f}%"
    )

    st.write(
        f"Uniqueness: "
        f"{scores['uniqueness']:.2f}%"
    )

    st.write(
        f"Overall: "
        f"{scores['overall']:.2f}%"
    )
 # Clean button
    if st.button("Clean Dataset"):

        cleaned_df = clean_data(df)

        st.success(
            "Dataset Cleaned Successfully!"
        )

        st.write(cleaned_df.head())

        # Download cleaned dataset
        csv = cleaned_df.to_csv(
            index=False
        ).encode('utf-8')

        st.download_button(
            "Download Cleaned Dataset",
            csv,
            "cleaned_dataset.csv",
            "text/csv"
        )
        # --------------------------------
    # PDF Report Button
    # --------------------------------

    if st.button("Generate PDF Report"):

        report_path = generate_report(
            uploaded_file.name,
            rows,
            cols,
            scores['completeness'],
            scores['uniqueness'],
            scores['overall']
        )

        with open(report_path, "rb") as file:

            st.download_button(
                label="Download Report",
                data=file,
                file_name="dataset_report.pdf",
                mime="application/pdf"
            )