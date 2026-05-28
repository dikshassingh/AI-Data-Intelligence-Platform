#ai cleaning and recommendation system
import streamlit as st

def ai_recommendations(df):

    rows, cols = df.shape

    total_cells = rows * cols

    missing_cells = df.isnull().sum().sum()

    missing_percentage = (
        missing_cells / total_cells
    ) * 100

    if missing_percentage > 20:

        st.warning(
            "High missing values detected."
        )

    elif missing_percentage > 0:

        st.info(
            "Some missing values detected."
        )

    else:

        st.success(
            "No missing values detected."
        )

    if df.duplicated().sum() > 0:

        st.warning(
            "Duplicate rows detected."
        )