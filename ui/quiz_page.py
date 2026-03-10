import streamlit as st
from utils.session import init_session
from components.quiz_engine import generate_quiz
from utils.database import update_stat, save_quiz_history, get_quiz_history


def quiz_page():
    init_session()

    st.header("📝 Quiz Generator")

    # ----------- FORM -----------
    with st.form("quiz_form"):
        topic = st.text_input("Enter topic")
        level = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])
        submit = st.form_submit_button("Generate Quiz")

    # ----------- GENERATE QUIZ -----------
    if submit and topic:

        progress = st.progress(0)
        status = st.empty()

        status.text("⚙️ Preparing request...")
        progress.progress(20)

        status.text("🤖 Generating quiz...")
        with st.spinner("AI working..."):
            quiz = generate_quiz(topic, level)

        progress.progress(80)
        status.text("📦 Finalizing...")

        st.session_state.quiz = quiz
        st.session_state.current_topic = topic
        st.session_state.quiz_submitted = False

        progress.progress(100)
        status.text("✅ Quiz Ready!")

    # ----------- DISPLAY QUIZ -----------
    quiz = st.session_state.get("quiz")

    if quiz:
        st.divider()
        st.subheader("📋 Answer the questions")

        for i, q in enumerate(quiz):
            st.write(f"**Q{i+1}. {q['question']}**")
            st.radio(
                "Select answer",
                q["options"],
                key=f"q{i}"
            )

        # ----------- SUBMIT BUTTON -----------
        if st.button("Submit Quiz") and not st.session_state.get("quiz_submitted"):

            score = 0

            for i, q in enumerate(quiz):
                if st.session_state.get(f"q{i}") == q["answer"]:
                    score += 1

            st.success(f"🎉 Your Score: {score}/{len(quiz)}")

            # Update stats once
            update_stat(st.session_state.user_email, "quizzes_taken")
            st.session_state.quizzes_taken += 1

            # Save history
            save_quiz_history(
                st.session_state.user_email,
                st.session_state.current_topic,
                score,
                len(quiz)
            )

            st.session_state.quiz_submitted = True

        st.divider()
        st.subheader("📜 Previous Quizzes")

        history = get_quiz_history(st.session_state.user_email)

        if history:
            for h in history:
                st.write(f"📘 Topic: {h[0]} | Score: {h[1]}/{h[2]} | 🕒 {h[3]}")
        else:
            st.info("No quiz history yet.")