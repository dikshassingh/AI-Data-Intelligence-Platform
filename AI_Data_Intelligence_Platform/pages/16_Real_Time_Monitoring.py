import streamlit as st
import pandas as pd
import plotly.express as px

from streamlit_autorefresh import (
    st_autorefresh
)

from anomaly_detector import (
    detect_anomalies
)

st.title("Real-Time Dataset Monitoring")

# --------------------------------
# Auto Refresh Every 10 Seconds
# --------------------------------

st_autorefresh(
    interval=10000,
    key="datarefresh"
)

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    # --------------------------------
    # Dataset Metrics
    # --------------------------------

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

    # --------------------------------
    # KPI Cards
    # --------------------------------

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Rows",
        rows
    )

    col2.metric(
        "Columns",
        cols
    )

    col3.metric(
        "Missing Values",
        missing_values
    )

    col4.metric(
        "Anomalies",
        anomaly_count
    )

    # --------------------------------
    # Live Visualization
    # --------------------------------

    numeric_columns = df.select_dtypes(
        include=['number']
    ).columns.tolist()

    if numeric_columns:

        selected_column = st.selectbox(
            "Select Column",
            numeric_columns
        )

        st.subheader(
            "Live Distribution"
        )

        fig = px.histogram(
            df,
            x=selected_column
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader(
            "Live Box Plot"
        )

        fig2 = px.box(
            df,
            y=selected_column
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    # --------------------------------
    # Anomaly Table
    # --------------------------------

    if anomalies is not None:

        st.subheader(
            "Detected Anomalies"
        )

        st.dataframe(anomalies)