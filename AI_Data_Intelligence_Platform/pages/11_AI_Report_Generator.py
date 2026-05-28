import streamlit as st
import pandas as pd

from anomaly_detector import (
    detect_anomalies
)

from report_generator import (
    generate_report
)

st.title("AI Report Generator")

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")

    st.write(df.head())

    rows, cols = df.shape

    missing_values = (
        df.isnull().sum().sum()
    )

    anomalies = detect_anomalies(df)

    anomaly_count = (
        len(anomalies)
        if anomalies is not None
        else 0
    )

    if st.button("Generate AI Report"):

        report_path = generate_report(
            uploaded_file.name,
            rows,
            cols,
            missing_values,
            anomaly_count
        )

        st.success(
            "AI Report Generated!"
        )

        with open(
            report_path,
            "rb"
        ) as file:

            st.download_button(
                label="Download Report",
                data=file,
                file_name="AI_Report.pdf",
                mime="application/pdf"
            )