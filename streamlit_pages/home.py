import streamlit as st

def home():

    # Custom Background
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(
                135deg,
                #dff6ff,
                #ffe6f2
            );
        }
        
        h1 {
            color: #0b3d91;
        }
        
        </style>
        """,
        unsafe_allow_html=True
    )


    st.markdown(
        """
        <h1 style='text-align: center; font-size: 45px;'>
        🏙️ <b>Smart City Optimization</b>
        </h1>
        """,
        unsafe_allow_html=True
    )


    st.markdown(
        """
        <p style='text-align: center; font-size: 20px;'>
        AI-powered system for smarter cities using 
        <b>Machine Learning</b> and <b>Data Analytics</b>.
        </p>
        """,
        unsafe_allow_html=True
    )


    st.divider()


    st.markdown(
        """
        <p style='text-align: center; font-size: 18px;'>
        <b>"Building smarter cities through intelligent technology and innovation."</b>
        </p>
        """,
        unsafe_allow_html=True
    )