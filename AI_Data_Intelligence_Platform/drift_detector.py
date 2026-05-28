from scipy.stats import ks_2samp

# --------------------------------
# Detect data drift
# --------------------------------

def detect_drift(df_old, df_new):

    drift_results = {}

    numeric_columns = df_old.select_dtypes(
        include=['number']
    ).columns

    for column in numeric_columns:

        if column in df_new.columns:

            stat, p_value = ks_2samp(
                df_old[column].dropna(),
                df_new[column].dropna()
            )

            drift_detected = (
                p_value < 0.05
            )

            drift_results[column] = {

                "P-Value": round(
                    p_value,
                    5
                ),

                "Drift Detected":
                drift_detected
            }

    return drift_results