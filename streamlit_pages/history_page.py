import streamlit as st
import pandas as pd

def history():

    st.title("📜 Prediction History")

    file = "history/prediction_history.csv"

    df = pd.read_csv(file)

    st.dataframe(df)

    st.write(f"Total Predictions : {len(df)}")

    # Clear History Button
    if st.button("🗑 Clear Prediction History"):

        empty_df = pd.DataFrame(columns=["Date", "Module", "Prediction"])

        empty_df.to_csv(file, index=False)

        st.success("Prediction History Cleared Successfully!")

        st.rerun()