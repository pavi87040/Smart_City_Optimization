import streamlit as st

from streamlit_pages.home import home
from streamlit_pages.traffic_page import traffic
from streamlit_pages.water_page import water
from streamlit_pages.dashboard import dashboard
from streamlit_pages.history_page import history
from streamlit_pages.map_page import smart_map
from streamlit_pages.login import login

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Smart City Optimization",
    layout="wide"
)

# -----------------------------
# Session State
# -----------------------------
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

# -----------------------------
# Login Page
# -----------------------------
if not st.session_state["logged_in"]:

    login()

# -----------------------------
# Main Application
# -----------------------------
else:

    # Logout Button
    if st.sidebar.button("🚪 Logout"):
        st.session_state["logged_in"] = False
        st.rerun()

    # Sidebar Navigation
    page = st.sidebar.selectbox(
        "Navigation",
        [
            "Home",
            "Traffic",
            "Water",
            "Dashboard",
            "History",
            "Map"
        ]
    )

    # Page Routing
    if page == "Home":
        home()

    elif page == "Traffic":
        traffic()

    elif page == "Water":
        water()

    elif page == "Dashboard":
        dashboard()

    elif page == "History":
        history()

    elif page == "Map":
        smart_map()