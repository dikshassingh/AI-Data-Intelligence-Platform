import streamlit as st
import pandas as pd

from sklearn.model_selection import (
    train_test_split
)

from sklearn.linear_model import (
    LinearRegression
)

from sklearn.metrics import (
    r2_score
)

from model_manager import (
    save_model,
    load_model
)

st.title("AI Model Deployment")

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

    if len(numeric_columns) >= 2:

        target_column = st.selectbox(
            "Select Target Column",
            numeric_columns
        )

        if st.button("Train & Save Model"):

            # --------------------------------
            # Prepare Data
            # --------------------------------

            df = df.dropna()

            X = df.drop(
                columns=[target_column]
            )

            y = df[target_column]

            X = X.select_dtypes(
                include=['number']
            )

            X_train, X_test, y_train, y_test = (
                train_test_split(
                    X,
                    y,
                    test_size=0.2,
                    random_state=42
                )
            )

            # --------------------------------
            # Train Model
            # --------------------------------

            model = LinearRegression()

            model.fit(
                X_train,
                y_train
            )

            predictions = model.predict(
                X_test
            )

            score = r2_score(
                y_test,
                predictions
            )

            # --------------------------------
            # Save Model
            # --------------------------------

            save_model(
                model,
                "trained_model.pkl"
            )

            st.success(
                "Model trained & saved!"
            )

            st.write(
                f"Model Accuracy: {score:.4f}"
            )

    # --------------------------------
    # Load Existing Model
    # --------------------------------

    if st.button("Load Saved Model"):

        model = load_model(
            "trained_model.pkl"
        )

        st.success(
            "Saved model loaded successfully!"
        )

        st.write(model)