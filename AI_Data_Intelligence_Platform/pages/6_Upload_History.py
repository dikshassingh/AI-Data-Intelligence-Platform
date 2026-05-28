import streamlit as st

from database import (
    get_upload_history
)

st.title("Upload History")

history = get_upload_history()

for row in history:

    st.write(f"""
    File: {row[1]}
    | Rows: {row[2]}
    | Columns: {row[3]}
    | Uploaded: {row[4]}
    """)