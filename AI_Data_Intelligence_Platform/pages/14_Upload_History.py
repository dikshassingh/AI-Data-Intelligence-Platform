import streamlit as st
import pandas as pd

from history_manager import (
    save_history,
    get_history
)

st.title("Dataset Upload History")

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    rows, cols = df.shape

    save_history(
        uploaded_file.name,
        rows,
        cols
    )

    st.success(
        "Dataset saved to history!"
    )

# --------------------------------
# Display history
# --------------------------------

history = get_history()

if history:

    history_df = pd.DataFrame(
        history,
        columns=[
            "ID",
            "Filename",
            "Rows",
            "Columns",
            "Upload Time"
        ]
    )

    st.subheader("Upload History")

    st.dataframe(history_df)