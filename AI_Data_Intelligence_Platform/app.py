import streamlit as st
import pandas as pd
from auth import authenticator

from cleaner import clean_data
from quality import calculate_quality
from visualizer import (
    show_missing_chart,
    show_heatmap
)
from ai_recommender import ai_recommendations
from model_recommender import recommend_model
#import streamlit as st

st.set_page_config(
    page_title="AI Dataset Cleaner",
    layout="wide"
)
name, authentication_status, username = (
    authenticator.login(
        "Login",
        "main"
    )
)

if authentication_status is False:

    st.error(
        "Incorrect username or password"
    )

elif authentication_status is None:

    st.warning(
        "Please login"
    )

elif authentication_status:

    authenticator.logout(
        "Logout",
        "sidebar"
    )

    st.sidebar.success(
        f"Welcome {name}"
    )

# --------------------------------
# Sidebar
# --------------------------------

st.sidebar.title("AI Dataset Cleaner")

st.sidebar.success(
    "Select a page above."
)

# --------------------------------
# Main Dashboard
# --------------------------------

st.title("AI-Powered Dataset Intelligence Platform")

st.markdown("""
### Features Included

✅ Dataset Upload  
✅ Data Cleaning  
✅ Data Quality Analysis  
✅ Data Visualization  
✅ AI Cleaning Recommendations  
✅ Dataset Recommendation System  
✅ ML Model Recommendation  
✅ Chat With Dataset  
✅ OCR & PDF Support (Coming Soon)
""")

st.info(
    "Use the sidebar to navigate between modules."
)

# --------------------------------
# Page Config
# --------------------------------

st.set_page_config(
    page_title="AI Dataset Cleaner",
    layout="wide"
)

st.title("AI Dataset Cleaner")

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.write(df.head())

    # Quality Scores
    scores = calculate_quality(df)

    st.subheader("Data Quality Scores")

    st.write(
        f"Completeness: "
        f"{scores['completeness']:.2f}%"
    )

    st.write(
        f"Uniqueness: "
        f"{scores['uniqueness']:.2f}%"
    )

    st.write(
        f"Overall: "
        f"{scores['overall']:.2f}%"
    )

    # Charts
    st.subheader("Missing Values Chart")
    show_missing_chart(df)

    st.subheader("Correlation Heatmap")
    show_heatmap(df)

    # AI Recommendations
    st.subheader("AI Recommendations")
    ai_recommendations(df)

    # Model Recommendation
    st.subheader("Model Recommendation")

    model = recommend_model(df)

    st.info(model)

    # Cleaning
    if st.button("Clean Dataset"):

        cleaned_df = clean_data(df)

        st.success(
            "Dataset Cleaned Successfully!"
        )

        st.write(cleaned_df.head())

        csv = cleaned_df.to_csv(
            index=False
        ).encode('utf-8')

        st.download_button(
            "Download Cleaned Dataset",
            csv,
            "cleaned_dataset.csv",
            "text/csv"
        )