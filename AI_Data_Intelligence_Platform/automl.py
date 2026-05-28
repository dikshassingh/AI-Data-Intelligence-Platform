from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

# --------------------------------
# Train ML models automatically
# --------------------------------

def run_automl(df, target_column):

    # Drop missing values
    df = df.dropna()

    # Keep only numeric columns
    df = df.select_dtypes(
        include=['number']
    )

    # Features and target
    X = df.drop(columns=[target_column])

    y = df[target_column]

    # Split dataset
    X_train, X_test, y_train, y_test = (
        train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )
    )

    results = {}

    # --------------------------------
    # Linear Regression
    # --------------------------------

    lr_model = LinearRegression()

    lr_model.fit(X_train, y_train)

    lr_predictions = lr_model.predict(X_test)

    lr_score = r2_score(
        y_test,
        lr_predictions
    )

    results["Linear Regression"] = lr_score

    # --------------------------------
    # Random Forest
    # --------------------------------

    rf_model = RandomForestRegressor()

    rf_model.fit(X_train, y_train)

    rf_predictions = rf_model.predict(X_test)

    rf_score = r2_score(
        y_test,
        rf_predictions
    )

    results["Random Forest"] = rf_score

    return results