# --------------------------------
# Compare datasets
# --------------------------------

def compare_datasets(df1, df2):

    comparison = {}

    # Shape comparison
    comparison["Dataset 1 Shape"] = (
        df1.shape
    )

    comparison["Dataset 2 Shape"] = (
        df2.shape
    )

    # Column comparison
    columns1 = set(df1.columns)

    columns2 = set(df2.columns)

    comparison["Common Columns"] = list(
        columns1.intersection(columns2)
    )

    comparison["Only in Dataset 1"] = list(
        columns1 - columns2
    )

    comparison["Only in Dataset 2"] = list(
        columns2 - columns1
    )

    # Missing values
    comparison["Dataset 1 Missing"] = int(
        df1.isnull().sum().sum()
    )

    comparison["Dataset 2 Missing"] = int(
        df2.isnull().sum().sum()
    )

    return comparison