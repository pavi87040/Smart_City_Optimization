from datetime import datetime
import streamlit as st
import pandas as pd
import joblib
import os

# Load Model
model = joblib.load("models/water_model.pkl")


def water():

    st.title("💧 Water Consumption Prediction")

    st.write(
        "Enter water usage details to predict total consumption."
    )

    bathroom = st.number_input(
        "🚿 Bathroom Water (Liters)",
        min_value=0.0,
        value=50.0
    )

    kitchen = st.number_input(
        "🍳 Kitchen Water (Liters)",
        min_value=0.0,
        value=30.0
    )

    laundry = st.number_input(
        "👕 Laundry Water (Liters)",
        min_value=0.0,
        value=40.0
    )

    gardening = st.number_input(
        "🌱 Gardening Water (Liters)",
        min_value=0.0,
        value=20.0
    )

    year = st.number_input(
        "📅 Year",
        min_value=2020,
        max_value=2035,
        value=2024
    )


    if st.button("🔮 Predict Water Usage"):


        # Input Data
        data = pd.DataFrame({

            "Bathroom_Liters": [bathroom],
            "Kitchen_Liters": [kitchen],
            "Laundry_Liters": [laundry],
            "Gardening_Liters": [gardening],
            "Year": [year]

        })


        # Show input values for checking
        st.subheader("Input Values")
        st.dataframe(data)


        # Prediction
        prediction = model.predict(data)


        result = round(prediction[0],2)


        st.success(
            f"💧 Predicted Total Water Usage: {result} Liters"
        )


        # Save History

        os.makedirs("history", exist_ok=True)

        history = pd.DataFrame({

            "Date":[
                datetime.now().strftime("%d-%m-%Y %I:%M %p")
            ],

            "Module":["Water"],

            "Prediction":[result]

        })


        history.to_csv(
            "history/prediction_history.csv",
            mode="a",
            header=False,
            index=False
        )


        # Download Report

        report = pd.DataFrame({

            "Bathroom (L)": [bathroom],

            "Kitchen (L)": [kitchen],

            "Laundry (L)": [laundry],

            "Gardening (L)": [gardening],

            "Year": [year],

            "Predicted Water Usage (L)": [result]

        })


        csv = report.to_csv(index=False)


        st.download_button(

            label="📄 Download Water Report",

            data=csv,

            file_name="water_prediction_report.csv",

            mime="text/csv"

        )


        # AI Recommendation

        st.subheader("🤖 AI Recommendations")


        if result > 500:

            st.error("🚨 High Water Consumption")

            st.write("✅ Reduce unnecessary water usage")

            st.write("✅ Check leakage problems")

            st.write("✅ Use rainwater harvesting")


        elif result > 200:

            st.warning("⚠️ Moderate Water Consumption")

            st.write("✅ Monitor daily water usage")

            st.write("✅ Improve conservation methods")


        else:

            st.success("🌱 Excellent Water Conservation")

            st.write("Keep maintaining efficient water usage.")