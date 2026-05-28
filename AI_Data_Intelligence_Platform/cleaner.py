#cleaning
import pandas as pd

def clean_data(df):

    # Remove duplicates
    df = df.drop_duplicates()

    # Fill numeric null values
    numeric_columns = df.select_dtypes(include=['number']).columns

    for col in numeric_columns:
        df[col] = df[col].fillna(df[col].mean())

    # Fill text null values
    text_columns = df.select_dtypes(include=['object']).columns

    for col in text_columns:
        df[col] = df[col].fillna("Unknown")

    return df