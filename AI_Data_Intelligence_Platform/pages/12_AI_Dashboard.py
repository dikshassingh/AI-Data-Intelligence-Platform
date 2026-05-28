import streamlit as st
import pandas as pd
import plotly.express as px

from quality import (
    calculate_quality_score
)

st.title("AI Dashboard Analytics")

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    # --------------------------------
    # Dataset Preview
    # --------------------------------

    st.subheader("Dataset Preview")

    st.write(df.head())

    # --------------------------------
    # KPI Metrics
    # --------------------------------

    rows, cols = df.shape

    missing_values = (
        df.isnull().sum().sum()
    )

    duplicates = (
        df.duplicated().sum()
    )

    quality_scores = (
        calculate_quality_score(df)
    )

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
        "Quality Score",
        f"{quality_scores['Overall']}%"
    )

    # --------------------------------
    # Numeric Columns
    # --------------------------------

    numeric_columns = df.select_dtypes(
        include=['number']
    ).columns.tolist()

    # --------------------------------
    # Interactive Charts
    # --------------------------------

    if numeric_columns:

        selected_column = st.selectbox(
            "Select Numeric Column",
            numeric_columns
        )

        # Histogram
        st.subheader("Distribution Chart")

        fig = px.histogram(
            df,
            x=selected_column
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # Box Plot
        st.subheader("Box Plot")

        fig2 = px.box(
            df,
            y=selected_column
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

        # Scatter Plot
        if len(numeric_columns) >= 2:

            x_axis = st.selectbox(
                "Select X Axis",
                numeric_columns,
                key="x"
            )

            y_axis = st.selectbox(
                "Select Y Axis",
                numeric_columns,
                key="y"
            )

            st.subheader("Scatter Plot")

            fig3 = px.scatter(
                df,
                x=x_axis,
                y=y_axis
            )

            st.plotly_chart(
                fig3,
                use_container_width=True
            )