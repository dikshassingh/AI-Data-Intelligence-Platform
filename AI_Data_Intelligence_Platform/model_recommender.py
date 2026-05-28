#suggest array model
def recommend_model(df):

    target_type = "classification"

    numeric_columns = len(
        df.select_dtypes(include=['number']).columns
    )

    if numeric_columns > 5:

        return "Recommended Model: Random Forest"

    return "Recommended Model: Logistic Regression"