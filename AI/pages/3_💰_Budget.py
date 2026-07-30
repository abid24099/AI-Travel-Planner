import streamlit as st

from utils.style import load_css
from utils.sidebar import show_sidebar
from utils.budget import calculate_budget


load_css()

show_sidebar()



st.title("💰 Smart Travel Budget Planner")


st.image(
    "https://images.unsplash.com/photo-1554224155-6726b3ff858f",
    use_container_width=True
)



st.markdown(
"""
## 💵 Plan Your Trip Budget Easily

Estimate your travel expenses before starting your journey.

Our budget planner helps you calculate:

🏨 Hotel expenses  
🍽 Food expenses  
🚗 Transportation costs  
🎟 Activities expenses  
🛍 Miscellaneous spending  

Create a realistic travel plan according to your budget.
"""
)



st.markdown("---")



col1, col2, col3 = st.columns(3)



with col1:

    st.info(
"""
🏨

**Hotel Planning**

Estimate accommodation expenses.
"""
    )


with col2:

    st.success(
"""
📊

**Expense Analysis**

Understand your travel spending.
"""
    )


with col3:

    st.warning(
"""
💰

**Budget Checking**

Compare your plan with your budget.
"""
    )



st.markdown("---")



destination = st.session_state.get("destination")



if not destination:

    st.info(
        "⬅️ Please select a destination from the Home page to start planning your travel budget."
    )

    st.stop()



st.success(
    f"📍 Creating budget plan for {destination}"
)



st.subheader("👥 Trip Information")



travelers = st.number_input(

    "Number of Travelers",

    min_value=1,

    value=1

)



days = st.number_input(

    "Number of Days",

    min_value=1,

    value=3

)



st.subheader("💵 Estimated Expenses")



hotel = st.number_input(

    "🏨 Hotel Cost Per Night (PKR)",

    min_value=0,

    value=10000

)



food = st.number_input(

    "🍽 Food Cost Per Person Per Day (PKR)",

    min_value=0,

    value=2500

)



transport = st.number_input(

    "🚗 Transport Cost (PKR)",

    min_value=0,

    value=5000

)



activities = st.number_input(

    "🎟 Activities Cost (PKR)",

    min_value=0,

    value=3000

)



misc = st.number_input(

    "🛍 Miscellaneous Cost (PKR)",

    min_value=0,

    value=2000

)



st.subheader("💳 Your Total Available Budget")



user_budget = st.number_input(

    "Enter your total budget (PKR)",

    min_value=0,

    value=50000

)



if st.button("💰 Calculate Budget"):


    budget_result = calculate_budget(

        travelers,

        days,

        hotel,

        food,

        transport,

        activities,

        misc,

        user_budget

    )



    st.markdown("---")


    st.subheader("📊 Budget Summary")



    col1, col2 = st.columns(2)



    with col1:


        st.metric(

            "Estimated Trip Cost",

            f"{budget_result['total_cost']:,} PKR"

        )


    with col2:


        st.metric(

            "Available Budget",

            f"{budget_result['user_budget']:,} PKR"

        )



    st.metric(

        "Remaining Budget",

        f"{budget_result['remaining_budget']:,} PKR"

    )



    st.markdown("---")


    st.subheader("📋 Expense Breakdown")



    st.write(

        f"""

🏨 Hotel:

{budget_result['hotel_cost']:,} PKR


🍽 Food:

{budget_result['food_cost']:,} PKR


🚗 Transport:

{budget_result['transport_cost']:,} PKR


🎟 Activities:

{budget_result['activities_cost']:,} PKR


🛍 Miscellaneous:

{budget_result['miscellaneous_cost']:,} PKR

"""

    )



    st.markdown("---")



    if budget_result["status"] == "Over Budget":


        st.error(

"""
⚠️ This travel plan seems out of your budget.


Suggestions:

🏨 Choose a cheaper hotel

📅 Reduce number of travel days

🍽 Adjust food expenses

🎟 Reduce activity expenses

💰 Increase your total budget
"""
        )


    else:


        st.success(

            "✅ Great! Your travel plan is within your budget."

        )