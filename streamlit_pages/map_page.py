import streamlit as st
import folium
from streamlit_folium import st_folium

def smart_map():

    st.title("🗺 Smart City Map")

    # Chennai center
    m = folium.Map(
        location=[13.0827, 80.2707],
        zoom_start=11
    )

    # Anna Nagar
    folium.Marker(
        [13.0878,80.2101],
        popup="Anna Nagar\n🟢 Low Traffic",
        tooltip="Anna Nagar",
        icon=folium.Icon(color="green")
    ).add_to(m)

    # T Nagar
    folium.Marker(
        [13.0418,80.2341],
        popup="T Nagar\n🟡 Medium Traffic",
        tooltip="T Nagar",
        icon=folium.Icon(color="orange")
    ).add_to(m)

    # Guindy
    folium.Marker(
        [13.0067,80.2206],
        popup="Guindy\n🔴 Heavy Traffic",
        tooltip="Guindy",
        icon=folium.Icon(color="red")
    ).add_to(m)

    # Velachery
    folium.Marker(
        [12.9815,80.2180],
        popup="Velachery\n💧 Normal Water Usage",
        tooltip="Velachery",
        icon=folium.Icon(color="blue")
    ).add_to(m)

    st_folium(
        m,
        width=900,
        height=500
    )