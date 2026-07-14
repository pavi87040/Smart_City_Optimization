import streamlit as st
import pandas as pd

def dashboard():

    st.title("📊 Smart City Analytics")

    # Load datasets
    traffic = pd.read_csv("datasets/traffic/smart_traffic_management_dataset.csv")
    water = pd.read_csv("datasets/water/household_water_consumption.csv")

    st.header("🏙️ Smart City Analytics Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("🚗 Total Traffic Records", len(traffic))

    with col2:
        st.metric("💧 Water Records", len(water))

    with col3:
        st.metric(
            "🚦 Avg Traffic Volume",
            round(traffic["traffic_volume"].mean(), 2)
        )

    with col4:
        st.metric(
            "💧 Avg Water Usage",
            round(water["Total_Liters"].mean(), 2)
        )

    st.divider()

    # Traffic Analytics
    st.header("🚦 Traffic Analytics")

    st.subheader("Traffic Volume Trend")
    st.line_chart(traffic["traffic_volume"])

    st.subheader("Vehicle Distribution")

    vehicle_data = pd.DataFrame({
        "Cars": [traffic["vehicle_count_cars"].sum()],
        "Trucks": [traffic["vehicle_count_trucks"].sum()],
        "Bikes": [traffic["vehicle_count_bikes"].sum()]
    })

    st.bar_chart(vehicle_data.T)

    st.divider()

    # Water Analytics
    st.header("💧 Water Analytics")

    st.subheader("Water Consumption Trend")

    st.line_chart(water["Total_Liters"])

    st.subheader("Water Usage by Category")

    water_data = pd.DataFrame({
        "Bathroom": [water["Bathroom_Liters"].sum()],
        "Kitchen": [water["Kitchen_Liters"].sum()],
        "Laundry": [water["Laundry_Liters"].sum()],
        "Gardening": [water["Gardening_Liters"].sum()]
    })

    st.bar_chart(water_data.T)

    st.divider()

    # AI Insights
    st.header("🤖 AI-Based Insights")

    st.success(
        "🚦 Reduce traffic congestion during peak hours using prediction models."
    )

    st.info(
        "🚥 Optimize traffic signals based on AI traffic forecasting."
    )

    st.warning(
        "🚌 Encourage public transport to reduce vehicle density."
    )

    st.success(
        "💧 Promote water conservation in high-consumption areas."
    )

    st.divider()

    st.success("✅ Smart City Analytics System Running Successfully")