from sklearn.ensemble import IsolationForest

# --------------------------------
# Detect anomalies
# --------------------------------

def detect_anomalies(df):

    numeric_df = df.select_dtypes(
        include=['number']
    )

    if numeric_df.empty:

        return None

    model = IsolationForest(
        contamination=0.05,
        random_state=42
    )

    predictions = model.fit_predict(
        numeric_df
    )

    df['Anomaly'] = predictions

    anomalies = df[
        df['Anomaly'] == -1
    ]

    return anomalies