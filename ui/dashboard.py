import streamlit as st

def dashboard():
    st.title("🎓 StudyPro Dashboard")
    st.write("Welcome to your AI learning assistant 🚀")

    col1, col2, col3 = st.columns(3)

    col1.metric("Topics Studied", st.session_state.topics_learned)
    col2.metric("Quizzes Taken", st.session_state.quizzes_taken)
    col3.metric("Slides Created", st.session_state.slides_created)