import streamlit as st

from utils.style import load_css
from utils.sidebar import show_sidebar


st.set_page_config(

    page_title="AI Travel Planner",

    page_icon="🌍",

    layout="centered",

    initial_sidebar_state="expanded"

)


load_css()

show_sidebar()


st.title("🌍 AI Travel Planner")

st.subheader("Welcome!")

st.write(

"""
Use the navigation menu on the left to explore the features.

✔ 🏠 Home

✔ 🏨 Hotels & Attractions

✔ 💰 Budget Planner

✔ 🤖 AI Chatbot

✔ 🌤 Weather Forecast
"""

)

st.info(
    "Select a page from the sidebar to start planning your trip."
)