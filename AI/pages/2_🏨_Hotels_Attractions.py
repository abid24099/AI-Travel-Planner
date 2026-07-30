import streamlit as st

from utils.style import load_css
from utils.sidebar import show_sidebar
from utils.ollama_chat import get_hotels_and_attractions


load_css()

show_sidebar()


# -----------------------------
# Page Introduction (Always Visible)
# -----------------------------

st.title("🏨 Hotels & Attractions")


st.image(
    "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee",
    use_container_width=True
)


st.markdown(
    """
## 🌍 Discover Amazing Places Across Pakistan

Find comfortable hotels and explore beautiful tourist attractions
with the help of AI recommendations.

### ✨ What you can explore:

🏨 **Hotels**
- Recommended places to stay
- Estimated prices
- Hotel descriptions

📍 **Attractions**
- Famous tourist locations
- Best visiting time
- Travel information

🤖 **AI Powered Suggestions**
- Personalized recommendations according to your destination
"""
)


st.markdown("---")


# Feature cards

col1, col2, col3 = st.columns(3)


with col1:

    st.info(
        """
        🏨

        **Smart Hotel Search**

        Find suitable hotels
        for your trip.
        """
    )


with col2:

    st.success(
        """
        📍

        **Tourist Attractions**

        Discover beautiful
        places to visit.
        """
    )


with col3:

    st.warning(
        """
        🤖

        **AI Recommendations**

        Get travel suggestions
        instantly.
        """
    )


st.markdown("---")



# -----------------------------
# Destination Based Working Area
# -----------------------------


destination = st.session_state.get("destination")


if not destination:


    st.info(
        "⬅️ Please select a destination from the Home page to generate personalized hotel and attraction recommendations."
    )


    st.stop()



# Destination selected

st.success(
    f"📍 Showing AI recommendations for {destination}"
)



with st.spinner("🤖 AI is generating recommendations..."):

    data = get_hotels_and_attractions(destination)



if data is None:

    st.error(
        "Unable to generate recommendations. Please try again."
    )

    st.stop()



# -----------------------------
# Hotels Section
# -----------------------------


st.header("🏨 Recommended Hotels")


for hotel in data.get("hotels", []):


    st.markdown(

        f"""
<div style="
background:#F8F9FA;
padding:20px;
border-radius:15px;
margin-bottom:15px;
border-left:7px solid #0A3D62;
">

<h3>🏨 {hotel.get("name","Hotel")}</h3>

<p>
💰 <b>Price:</b>
{hotel.get("price","Not Available")}
</p>

<p>
{hotel.get("description","No description available")}
</p>

</div>
""",

        unsafe_allow_html=True
    )



# -----------------------------
# Attractions Section
# -----------------------------


st.header("📍 Recommended Attractions")


for place in data.get("attractions", []):


    st.markdown(

        f"""
<div style="
background:#F1FFF4;
padding:20px;
border-radius:15px;
margin-bottom:15px;
border-left:7px solid #2E8B57;
">

<h3>📍 {place.get("name","Attraction")}</h3>

<p>
🌸 <b>Best Time:</b>
{place.get("best_time","Not Available")}
</p>

<p>
{place.get("description","No description available")}
</p>

</div>
""",

        unsafe_allow_html=True
    )