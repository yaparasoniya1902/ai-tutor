import streamlit as st
from utils.session import init_session
from components.ai_engine import generate_explanation
from utils.database import update_stat, get_content_history


def tutor_page():
    init_session()

    st.header("🧠 AI Tutor")

    with st.form("tutor_form"):
        topic = st.text_input("Enter topic")
        level = st.selectbox("Difficulty", ["Beginner","Intermediate","Advanced"])
        submit = st.form_submit_button("Generate Explanation")

    if submit and topic:

        progress = st.progress(0)
        status = st.empty()

        status.text("⚙️ Preparing explanation...")
        progress.progress(25)

        status.text("🤖 AI thinking...")
        with st.spinner("Generating explanation..."):
            explanation = generate_explanation(topic, level)

        progress.progress(85)
        status.text("📚 Formatting response...")

        # Save explanation only once
        st.session_state.explanation = explanation
        st.session_state.new_explanation_generated = True

        progress.progress(100)
        status.text("✅ Ready!")

    result = st.session_state.get("explanation")

    if result:
        st.divider()
        st.subheader("📖 Explanation")
        st.write(result)

        # Update stats only once
        if st.session_state.get("new_explanation_generated"):
            update_stat(st.session_state.user_email, "topics_learned")
            st.session_state.topics_learned += 1
            st.session_state.new_explanation_generated = False

    st.divider()
    st.subheader("📚 Previous Tutor Topics")

    history = get_content_history(st.session_state.user_email, "Tutor")

    for h in history:
        st.write(f"{h[0]} - {h[1]}")