import streamlit as st

from utils.style import load_css
from utils.sidebar import show_sidebar
from utils.ollama_chat import chat


load_css()

show_sidebar()



# -----------------------------
# Page Introduction (Always Visible)
# -----------------------------

st.title("🤖 AI Travel Assistant")


st.image(
    "https://images.unsplash.com/photo-1488646953014-85cb44e25828",
    use_container_width=True
)


st.markdown(
    """
## 🌍 Your Personal AI Travel Guide

Ask questions and get smart travel assistance
for exploring Pakistan.

Your AI assistant can help with:

🗺 Destination information  
🏨 Hotel suggestions  
📍 Tourist attractions  
💰 Travel planning ideas  
🎒 Trip preparation tips  

Powered by local AI using Ollama.
"""
)


st.markdown("---")



# Feature cards

col1, col2, col3 = st.columns(3)



with col1:

    st.info(
        """
        🤖

        **AI Answers**

        Get instant travel
        information.
        """
    )


with col2:

    st.success(
        """
        🏔

        **Travel Knowledge**

        Explore Pakistan
        destinations.
        """
    )


with col3:

    st.warning(
        """
        💬

        **Smart Chat**

        Ask anything about
        your trip.
        """
    )



st.markdown("---")



# -----------------------------
# Destination Check
# -----------------------------


destination = st.session_state.get("destination")



if not destination:


    st.info(
        "⬅️ Please select a destination from the Home page to start chatting with your AI travel assistant."
    )


    st.stop()



# -----------------------------
# Chatbot Section
# -----------------------------


st.success(
    f"📍 AI Assistant ready for {destination}"
)



st.subheader("💬 Chat with your Travel Assistant")



if "messages" not in st.session_state:

    st.session_state.messages = []



for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])




user_input = st.chat_input(

    f"Ask something about {destination}..."

)



if user_input:


    st.session_state.messages.append(

        {
            "role":"user",
            "content":user_input
        }

    )


    with st.chat_message("user"):

        st.write(user_input)



    prompt = f"""

You are an AI travel assistant.

Destination:
{destination}

User question:
{user_input}

Give a helpful travel answer.

"""


    with st.spinner("🤖 AI is thinking..."):


        response = chat(prompt)



    st.session_state.messages.append(

        {
            "role":"assistant",
            "content":response
        }

    )



    with st.chat_message("assistant"):

        st.write(response)