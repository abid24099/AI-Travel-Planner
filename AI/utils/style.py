import streamlit as st


def load_css():

    st.markdown(
        """
<style>

/* Hide Streamlit Menu */

#MainMenu
{
visibility:hidden;
}

/* Hide Footer */

footer
{
visibility:hidden;
}

/* Sidebar */

section[data-testid="stSidebar"]
{
background:#0A3D62;
}


/* Sidebar Text */

section[data-testid="stSidebar"] *
{
color:white;
}


/* Sidebar Navigation */

section[data-testid="stSidebarNav"]
{
padding-top:15px;
}


/* Main Container */

.block-container
{
padding-top:2rem;
}


/* Buttons */

.stButton > button
{
background:#0A3D62;
color:white;
border-radius:10px;
border:none;
padding:10px;
font-weight:bold;
}


.stButton > button:hover
{
background:#145DA0;
color:white;
}


/* Inputs */

.stTextInput input,
.stNumberInput input,
.stSelectbox div
{
border-radius:10px;
}

</style>
""",
        unsafe_allow_html=True
    )