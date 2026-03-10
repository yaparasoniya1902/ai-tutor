import streamlit as st
import re
from utils.database import add_user, verify_user
from utils.database import get_user_stats


def valid_gmail(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@gmail\.com$'
    return re.match(pattern, email)


def login_page():

    st.markdown("""
    <style>
    .login-container {
        background: white;
        padding: 40px;
        border-radius: 16px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.08);
        max-width: 420px;
        margin: auto;
        margin-top: 8vh;
        text-align: center;
    }
    .title {
        font-size: 30px;
        font-weight: 700;
        color: #1f3c88;
        margin-bottom: 10px;
    }
    .subtitle {
        color: #666;
        margin-bottom: 25px;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="login-container">', unsafe_allow_html=True)
    st.markdown('<div class="title">🔐 StudyPro</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Login or Create Account</div>', unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["Login", "Sign Up"])

    # ---------------- LOGIN ----------------
    with tab1:
        email = st.text_input("Gmail", key="login_email")
        password = st.text_input("Password", type="password", key="login_pass")

        if st.button("Login", use_container_width=True):

            if not valid_gmail(email):
                st.error("Enter valid Gmail address")
            elif verify_user(email, password):
              st.session_state.logged_in = True
              st.session_state.user_email = email
              st.session_state.user_name = email.split("@")[0].title()

              topics, quizzes, slides = get_user_stats(email)

              st.session_state.topics_learned = topics
              st.session_state.quizzes_taken = quizzes
              st.session_state.slides_created = slides

              st.session_state.page = "Dashboard"
              st.success("Login successful")
              st.rerun()
            else:
                st.error("Invalid Gmail or Password")

    # ---------------- SIGNUP ----------------
    with tab2:
        new_email = st.text_input("Gmail", key="signup_email")
        new_password = st.text_input("Password", type="password", key="signup_pass")

        if st.button("Create Account", use_container_width=True):

            if not valid_gmail(new_email):
                st.error("Enter valid Gmail address")
            elif add_user(new_email, new_password):
                st.success("Account created successfully! Please login.")
            else:
                st.error("Gmail already exists")

    st.markdown('</div>', unsafe_allow_html=True)