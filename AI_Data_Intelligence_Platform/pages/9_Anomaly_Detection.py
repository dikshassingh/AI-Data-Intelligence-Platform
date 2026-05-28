import streamlit as st
import pandas as pd

from anomaly_detector import (
    detect_anomalies
)

st.title("AI Anomaly Detection")

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")

    st.write(df.head())

    if st.button("Detect Anomalies"):

        anomalies = detect_anomalies(df)

        if anomalies is not None:

            st.subheader(
                "Detected Anomalies"
            )

            st.write(anomalies)

            st.success(
                f"{len(anomalies)} anomalies detected!"
            )

        else:

            st.warning(
                "No numeric columns found."
            )