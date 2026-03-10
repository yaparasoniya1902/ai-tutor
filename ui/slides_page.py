import streamlit as st
from utils.session import init_session
from components.ppt_engine import generate_slides
from utils.database import (
    update_stat,
    save_slide_history,
    get_slide_history
)
from utils.ppt_generator import create_ppt_fast


def slides_page():
    init_session()

    st.header("📊 Slides Generator")

    # ----------- FORM -----------
    with st.form("slides_form"):
        topic = st.text_input("Enter topic")
        level = st.selectbox("Difficulty", ["Beginner","Intermediate","Advanced"])
        submit = st.form_submit_button("Generate Slides")

    # ----------- GENERATE SLIDES -----------
    if submit and topic:

        progress = st.progress(0)
        status = st.empty()

        status.text("⚙️ Preparing slides...")
        progress.progress(20)

        status.text("🤖 Generating slide content...")
        with st.spinner("Building slides..."):
            slides = generate_slides(topic, level)

        progress.progress(80)
        status.text("📦 Structuring slides...")

        # Save slides to session
        st.session_state.slides = slides
        st.session_state.current_slide_topic = topic
        st.session_state.new_slides_generated = True

        progress.progress(100)
        status.text("✅ Slides Ready!")

    # ----------- DISPLAY SLIDES -----------
    slides = st.session_state.get("slides")

    if slides:
        st.divider()
        st.subheader("🪄 Slide Preview")

        for slide in slides:
            st.markdown(f"### {slide['title']}")
            for p in slide["points"]:
                st.write("•", p)

        # ----------- UPDATE STATS ONLY ONCE -----------
        if st.session_state.get("new_slides_generated"):

            slide_count = len(slides)

            update_stat(st.session_state.user_email, "slides_created")
            st.session_state.slides_created += 1

            save_slide_history(
                st.session_state.user_email,
                st.session_state.current_slide_topic,
                slide_count
            )

            # Generate PPT ONLY once
            ppt_bytes = create_ppt_fast(slides)
            st.session_state.ppt_file = ppt_bytes

            st.session_state.new_slides_generated = False

        st.divider()

        # ----------- DOWNLOAD BUTTON -----------
        if "ppt_file" in st.session_state:
            st.download_button(
                label="⬇ Download StudyPro Slides",
                data=st.session_state.ppt_file,
                file_name="StudyPro_Presentation.pptx",
                mime="application/vnd.openxmlformats-officedocument.presentationml.presentation"
            )

    # ----------- HISTORY SECTION -----------
    st.divider()
    st.subheader("📜 Previous Slides")

    history = get_slide_history(st.session_state.user_email)

    if history:
        for h in history:
            st.write(f"📊 Topic: {h[0]} | 🧾 Slides: {h[1]} | 🕒 {h[2]}")
    else:
        st.info("No slide history yet.")