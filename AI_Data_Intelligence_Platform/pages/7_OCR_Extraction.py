import streamlit as st

from PIL import Image

from ocr_module import (
    extract_text_from_image,
    extract_text_from_pdf
)

st.title("OCR & PDF Extraction")

uploaded_file = st.file_uploader(
    "Upload Image or PDF",
    type=["png", "jpg", "jpeg", "pdf"]
)

if uploaded_file is not None:

    # IMAGE OCR
    if uploaded_file.type.startswith("image"):

        image = Image.open(uploaded_file)

        st.image(
            image,
            caption="Uploaded Image"
        )

        extracted_text = extract_text_from_image(
            image
        )

        st.subheader("Extracted Text")

        st.text_area(
            "OCR Output",
            extracted_text,
            height=300
        )

    # PDF EXTRACTION
    elif uploaded_file.type == "application/pdf":

        extracted_text = extract_text_from_pdf(
            uploaded_file
        )

        st.subheader("Extracted PDF Text")

        st.text_area(
            "PDF Output",
            extracted_text,
            height=300
        )