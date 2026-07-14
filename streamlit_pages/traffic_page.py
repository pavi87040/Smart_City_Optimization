from datetime import datetime
import os
import os
import streamlit as st
import pandas as pd
import joblib

# Load model and encoders
model = joblib.load("models/traffic_model.pkl")
weather_encoder = joblib.load("models/weather_encoder.pkl")
signal_encoder = joblib.load("models/signal_encoder.pkl")


def traffic():

    st.title("🚦 Traffic Signal Prediction")

    location = st.number_input("Location ID", 1, 5, 1)

    hour = st.slider("Hour", 0, 23, 12)

    day = st.slider("Day", 1, 31, 1)

    month = st.slider("Month", 1, 12, 1)

    traffic_volume = st.number_input("Traffic Volume", value=500)

    avg_speed = st.number_input("Average Vehicle Speed", value=40.0)

    cars = st.number_input("Cars", value=200)

    trucks = st.number_input("Trucks", value=30)

    bikes = st.number_input("Bikes", value=80)

    weather = st.selectbox(
        "Weather Condition",
        weather_encoder.classes_
    )

    temperature = st.number_input("Temperature", value=30.0)

    humidity = st.number_input("Humidity", value=60.0)

    accident = st.selectbox(
        "Accident Reported",
        [0, 1]
    )

    if st.button("Predict"):

        weather = weather_encoder.transform([weather])[0]

        data = pd.DataFrame([[
            location,
            hour,
            day,
            month,
            traffic_volume,
            avg_speed,
            cars,
            trucks,
            bikes,
            weather,
            temperature,
            humidity,
            accident
        ]], columns=[
            "location_id",
            "hour",
            "day",
            "month",
            "traffic_volume",
            "avg_vehicle_speed",
            "vehicle_count_cars",
            "vehicle_count_trucks",
            "vehicle_count_bikes",
            "weather_condition",
            "temperature",
            "humidity",
            "accident_reported"
        ])

        prediction = model.predict(data)
        history = pd.DataFrame({
    "Date":[datetime.now().strftime("%d-%m-%Y %I:%M %p")],
    "Module":["Traffic"],
    "Prediction":[prediction[0]]
})
        file = "history/prediction_history.csv"
        history.to_csv(
    file,
    mode="a",
    header=False,
    index=False
)

        signal = signal_encoder.inverse_transform(prediction)

        st.success(f"🚦 Predicted Signal Status: {signal[0]}")
        report = pd.DataFrame({
              "Location ID": [location],
              "Traffic Volume": [traffic_volume],
              "Average Speed": [avg_speed],
              "Cars": [cars],
              "Trucks": [trucks],
              "Bikes": [bikes],
              "Weather": [weather_encoder.inverse_transform([weather])[0]],
              "Temperature": [temperature],
              "Humidity": [humidity],
              "Accident": [accident],
                "Predicted Signal": [signal[0]]
})
        csv = report.to_csv(index=False)
        st.download_button(
    label="📄 Download Traffic Report",
    data=csv,
    file_name="traffic_prediction_report.csv",
    mime="text/csv"
)
        if traffic_volume > 800:
            st.subheader("🤖 AI Recommendations")
            st.warning("Heavy Traffic Detected")
            st.write("✅ Increase signal timing")
            st.write("✅ Suggest alternate routes")
            st.write("✅ Encourage public transport")
        elif traffic_volume > 400:
            st.subheader("🤖 AI Recommendations")
            st.info("Moderate Traffic")
            st.write("✅ Monitor traffic")
        else:
            st.subheader("🤖 AI Recommendations")
            st.success("Traffic Flow is Normal")