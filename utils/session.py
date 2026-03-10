import streamlit as st

def init_session():
    defaults = {
        "page": "Dashboard",
        "topic": "",
        "level": "Beginner",
        "quiz": None,
        "slides": None,
        "chat_history": []
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value