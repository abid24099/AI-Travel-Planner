import streamlit as st

from utils.style import load_css
from utils.sidebar import show_sidebar

load_css()
show_sidebar()


st.title("🌍 AI Travel Planner")

st.markdown(
"""
### Plan Smarter. Travel Better.

Discover Pakistan's most beautiful destinations using AI.

✔ AI Hotel Recommendations

✔ Tourist Attractions

✔ Weather Forecast

✔ Budget Planning

✔ AI Travel Assistant
"""
)

st.image(

    "https://images.unsplash.com/photo-1501785888041-af3ef285b470",

    use_container_width=True

)

st.markdown("---")

destinations=[

    "Hunza",

    "Skardu",

    "Murree",

    "Swat",

    "Naran",

    "Kaghan",

    "Fairy Meadows",

    "Lahore",

    "Islamabad",

    "Karachi",

    "Gilgit",

    "Chitral",

    "Neelum Valley",

    "Ziarat",

    "Gwadar"

]

destination=st.selectbox(

    "📍 Select Destination",

    destinations

)

travelers=st.number_input(

    "👥 Number of Travelers",

    min_value=1,

    value=1

)

days=st.number_input(

    "📅 Number of Days",

    min_value=1,

    value=3

)

if st.button("🚀 Start Planning"):

    st.session_state.destination=destination

    st.session_state.travelers=travelers

    st.session_state.days=days

    st.success(f"{destination} selected successfully!")

    st.balloons()