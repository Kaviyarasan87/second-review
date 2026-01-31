import streamlit as st

# Page configuration
st.set_page_config(
    page_title="PredMaint AI - UI Demo",
    page_icon="🔧",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Redirect to Home page
st.switch_page("pages/1_Home.py")
