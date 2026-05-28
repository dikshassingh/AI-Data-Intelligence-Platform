import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from forecasting import (
    forecast_data
)

st.title("AI Forecasting System")

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")

    st.write(df.head())

    numeric_columns = df.select_dtypes(
        include=['number']
    ).columns.tolist()

    if numeric_columns:

        selected_column = st.selectbox(
            "Select Numeric Column",
            numeric_columns
        )

        forecast_steps = st.slider(
            "Forecast Steps",
            1,
            20,
            5
        )

        if st.button("Generate Forecast"):

            series = df[
                selected_column
            ].dropna()

            forecast = forecast_data(
                series,
                forecast_steps
            )

            st.subheader(
                "Forecast Results"
            )

            st.write(forecast)

            # --------------------------------
            # Visualization
            # --------------------------------

            fig = go.Figure()

            fig.add_trace(
                go.Scatter(
                    y=series,
                    mode='lines',
                    name='Original Data'
                )
            )

            fig.add_trace(
                go.Scatter(
                    x=list(
                        range(
                            len(series),
                            len(series)
                            + forecast_steps
                        )
                    ),
                    y=forecast,
                    mode='lines',
                    name='Forecast'
                )
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )