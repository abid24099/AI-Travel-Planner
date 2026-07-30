import streamlit as st

from utils.style import load_css
from utils.sidebar import show_sidebar
from utils.weather import get_weather


load_css()

show_sidebar()



# -----------------------------
# Introduction Section
# -----------------------------


st.title("🌤 Weather Forecast")



st.image(

    "https://images.unsplash.com/photo-1561553543-afea8d8d1d7c",

    use_container_width=True

)



st.markdown(
"""
## 🌍 Check Weather Before Your Journey

Know the weather conditions before travelling
to your favorite destinations in Pakistan.

Get information about:

🌡 Temperature  
💧 Humidity  
🌧 Weather condition    
🧳 Travel planning suggestions  

Plan your trip according to weather conditions.
"""
)



st.markdown("---")



# -----------------------------
# Feature Cards
# -----------------------------


col1, col2, col3 = st.columns(3)



with col1:

    st.info(
"""
🌡

**Temperature**

Know current weather
conditions.
"""
    )



with col2:

    st.success(
"""
🌧

**Weather Status**

Check weather
conditions.
"""
    )



with col3:

    st.warning(
"""
🧳

**Travel Planning**

Choose better travel
times.
"""
    )



st.markdown("---")



# -----------------------------
# Destination Check
# -----------------------------


destination = st.session_state.get("destination")



if not destination:


    st.info(
        "⬅️ Please select a destination from Home page to check weather."
    )


    st.stop()



# -----------------------------
# Weather Section
# -----------------------------


st.success(

    f"📍 Weather information for {destination}"

)



if st.button("🌤 Check Weather"):



    with st.spinner("Fetching live weather data..."):


        weather_data = get_weather(destination)



    if weather_data is None:


        st.error(

            f"Weather information not found for {destination}."

        )


        st.warning(

            "Try selecting a different destination."

        )


        st.stop()



    st.markdown("---")


    st.subheader("Current Weather")



    col1, col2, col3 = st.columns(3)



    with col1:


        st.metric(

            "🌡 Temperature",

            f"{weather_data['temperature']} °C"

        )



    with col2:


        st.metric(

            "💧 Humidity",

            f"{weather_data['humidity']} %"

        )



    with col3:


        st.metric(

            "🌤 Condition",

            weather_data["description"].title()

        )



    st.markdown("---")



    st.info(

"""
🧳 Travel Tip:

Always check weather before planning
outdoor activities and sightseeing.
"""
    )



else:


    st.info(

        "Click 🌤 Check Weather to get live weather information."

    )