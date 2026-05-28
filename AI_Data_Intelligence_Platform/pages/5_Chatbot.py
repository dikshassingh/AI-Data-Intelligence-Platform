import streamlit as st
import pandas as pd

from chatbot import ask_dataset

st.title("Dataset Assistant")

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    # Read CSV
    df = pd.read_csv(uploaded_file)

    # Preview
    st.subheader("Dataset Preview")

    st.write(df.head())

    # Question input
    query = st.text_input(
        "Ask about your dataset"
    )

    # Generate response
    if query:

        response = ask_dataset(
            df,
            query
        )

        st.subheader("Assistant Response")

        st.text(response)