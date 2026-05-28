#charts and graphs
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

def show_missing_chart(df):

    missing_values = df.isnull().sum()

    fig, ax = plt.subplots(figsize=(10, 5))

    missing_values.plot(kind='bar', ax=ax)

    plt.xticks(rotation=45)

    st.pyplot(fig)

def show_heatmap(df):

    numeric_df = df.select_dtypes(include=['number'])

    if not numeric_df.empty:

        fig, ax = plt.subplots(figsize=(8, 6))

        sns.heatmap(
            numeric_df.corr(),
            annot=True,
            cmap='coolwarm',
            ax=ax
        )

        st.pyplot(fig)