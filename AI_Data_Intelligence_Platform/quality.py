# --------------------------------
# Calculate data quality score
# --------------------------------

def calculate_quality_score(df):

    rows, cols = df.shape

    total_cells = rows * cols

    missing_cells = (
        df.isnull().sum().sum()
    )

    duplicate_rows = (
        df.duplicated().sum()
    )

    completeness_score = (
        (total_cells - missing_cells)
        / total_cells
    ) * 100

    uniqueness_score = (
        (rows - duplicate_rows)
        / rows
    ) * 100

    overall_score = (
        completeness_score
        + uniqueness_score
    ) / 2

    return {
        "Completeness": round(
            completeness_score,
            2
        ),

        "Uniqueness": round(
            uniqueness_score,
            2
        ),

        "Overall": round(
            overall_score,
            2
        )
    }