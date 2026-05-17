import sys
import os

# Add project root to Python path
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

import streamlit as st

from agents.orchestrator import route_mission
from agents.email_agent import handle_email_task
from agents.browser_agent import handle_browser_task
from agents.general_agent import handle_general_task

from memory.memory_manager import (
    initialize_memory,
    save_mission,
    get_recent_missions
)

# =========================================
# INITIALIZE DATABASE
# =========================================

initialize_memory()

# =========================================
# AGENT P IMAGES
# =========================================

MISSION_IMAGE = (
    "https://static.wikia.nocookie.net/"
    "phineasandferb/images/7/7e/"
    "Perry_the_platypus.png/revision/latest"
    "?cb=20091021193514"
)

EXECUTION_IMAGE = (
    "https://static.wikia.nocookie.net/"
    "phineasandferb/images/0/03/"
    "Agent_P_saved_by_Santa.jpg/revision/latest"
    "?cb=20130901050019"
)

# =========================================
# PAGE CONFIG
# =========================================

st.set_page_config(
    page_title="Agent P",
    page_icon="🕵️",
    layout="wide"
)

# =========================================
# CUSTOM CSS
# =========================================

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
    color: white;
}

h1 {
    color: #4dd0e1;
    text-align: center;
}

.stTextInput > div > div > input {
    background-color: #1c1f26;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# =========================================
# HEADER
# =========================================

st.title("🕵️ Agent P Mission Control")

st.image(
    MISSION_IMAGE,
    width=250
)

st.markdown("""
### Welcome Major Monogram

Agent P is operational and ready for mission execution.
""")

st.divider()

# =========================================
# USER INPUT
# =========================================

user_input = st.text_input(
    "Enter Mission Directive"
)

# =========================================
# EXECUTE BUTTON
# =========================================

if st.button("Execute Mission"):

    if user_input.strip():

        # Execution Image
        st.image(
            EXECUTION_IMAGE,
            width=350
        )

        st.info(
            "Agent P is executing the mission..."
        )

        # Spinner
        with st.spinner(
            "Analyzing mission and coordinating agents..."
        ):

            # =========================================
            # ROUTE MISSION
            # =========================================

            selected_agent = route_mission(
                user_input
            )

            st.subheader(
                "Mission Routing"
            )

            st.success(
                f"Selected Agent: {selected_agent}"
            )

            # =========================================
            # EMAIL AGENT
            # =========================================

            if selected_agent == "EMAIL_AGENT":

                response = handle_email_task(
                    user_input
                )

            # =========================================
            # BROWSER AGENT
            # =========================================

            elif selected_agent == "BROWSER_AGENT":

                response = handle_browser_task(
                    user_input
                )

            # =========================================
            # GENERAL AGENT
            # =========================================

            else:

                response = handle_general_task(
                    user_input
                )

            # =========================================
            # SAVE MEMORY
            # =========================================

            save_mission(
                user_input,
                selected_agent,
                response
            )

        # =========================================
        # DISPLAY RESPONSE
        # =========================================

        st.subheader(
            "Agent P Response"
        )

        st.chat_message(
            "assistant"
        ).write(response)

    else:

        st.warning(
            "Please enter a mission directive."
        )

# =========================================
# SIDEBAR
# =========================================

st.sidebar.title(
    "📂 Mission History"
)

missions = get_recent_missions()

for mission in missions:

    st.sidebar.markdown(f"""
### 🛰️ Mission

**Directive:**  
{mission[0]}

**Assigned Agent:**  
{mission[1]}

**Timestamp:**  
{mission[3]}

---
""")