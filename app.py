import streamlit as st
import matplotlib.pyplot as plt
from utils.session import init_session
from ui.tutor_page import tutor_page
from ui.quiz_page import quiz_page
from ui.slides_page import slides_page
from ui.login_page import login_page
from utils.database import get_daily_activity
# -------- PAGE CONFIG --------
st.set_page_config(page_title="StudyPro", layout="wide")
init_session()

# -------- SESSION DEFAULTS --------
st.session_state.setdefault("logged_in", False)
st.session_state.setdefault("page", "Dashboard")
st.session_state.setdefault("user_name", "Soniya")

# -------- LOGIN CHECK --------
if not st.session_state.logged_in:
    from ui.login_page import login_page
    login_page()
    st.stop()

# -------- GLOBAL CSS --------
st.markdown("""
<style>

/* ===== APP BACKGROUND ===== */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(180deg,#eef3ff,#f9fbff);
}

/* ===== SIDEBAR ===== */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#1f3c88,#4b6cb7);
}
[data-testid="stSidebar"] * {
    color: black;
}

/* ===== WELCOME TEXT ===== */
.welcome {
    font-size: 36px;
    font-weight: 700;
    color: #1f3c88;
}

/* ===== STAT CARD ===== */
.stat-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    text-align: center;
    box-shadow: 0 4px 10px rgba(0,0,0,0.05);
    transition: 0.3s;
}
.stat-card:hover {
    box-shadow: 0 0 20px rgba(75,108,183,0.6);
    transform: translateY(-4px);
}

/* ===== ICON CARD ===== */
.icon-card {
    background: white;
    padding: 20px;
    border-radius: 16px;
    text-align: center;
    box-shadow: 0 4px 12px rgba(0,0,0,0.06);
    transition: 0.3s;
}
.icon-card:hover {
    box-shadow: 0 10px 30px rgba(75,108,183,0.5);
    transform: scale(1.05);
}
}

</style>
""", unsafe_allow_html=True)

# -------- AUTH CHECK --------
if not st.session_state.logged_in:
    login_page()
    st.stop()
# -------- SIDEBAR NAV --------
st.sidebar.title("📘 StudyPro")

if st.sidebar.button("🏠 Dashboard"):
    st.session_state.page = "Dashboard"
    st.rerun()

if st.sidebar.button("🧠 Tutor"):
    st.session_state.page = "Tutor"
    st.rerun()

if st.sidebar.button("📝 Quiz"):
    st.session_state.page = "Quiz"
    st.rerun()

if st.sidebar.button("📊 Slides"):
    st.session_state.page = "Slides"
    st.rerun()
st.sidebar.divider()

if st.sidebar.button("👤 Profile"):
    st.session_state.page = "Profile"
    st.rerun()

if st.sidebar.button("🚪 Logout"):
    st.session_state.clear()   # clears all session data
    st.session_state.page = "Login"
    st.rerun()

# ================= DASHBOARD =================
if st.session_state.page == "Dashboard":

    # ----- HEADER -----
    col1 = st.columns(1)[0]

    with col1:
        st.markdown(
        f'<div class="welcome">Welcome back, {st.session_state.user_name} 👋</div>',
        unsafe_allow_html=True
    )
    st.caption("Your AI learning workspace")

    # ----- STATS ROW -----
    s1, s2, s3 = st.columns(3)
    with s1:
        st.markdown(f"""
        <div style="
            background: linear-gradient(135deg,#667eea,#764ba2);
            padding:25px;
            border-radius:16px;
            color:white;
            text-align:center;
            box-shadow:0 6px 18px rgba(0,0,0,0.15);
            transition:0.3s;">
            <div style="font-size:32px;font-weight:700;">
                {st.session_state.topics_learned}
            </div>
            <div>📘 Topics Learned</div>
        </div>
        """, unsafe_allow_html=True)
    with s2:
        st.markdown(f"""
       <div style="
        background: linear-gradient(135deg,#11998e,#38ef7d);
        padding:25px;
        border-radius:16px;
        color:white;
        text-align:center;
        box-shadow:0 6px 18px rgba(0,0,0,0.15);">
        <div style="font-size:32px;font-weight:700;">
            {st.session_state.quizzes_taken}
        </div>
        <div>📝 Quizzes Taken</div>
    </div>
    """, unsafe_allow_html=True)

    with s3:
        st.markdown(f"""
    <div style="
        background: linear-gradient(135deg,#ff9966,#ff5e62);
        padding:25px;
        border-radius:16px;
        color:white;
        text-align:center;
        box-shadow:0 6px 18px rgba(0,0,0,0.15);">
        <div style="font-size:32px;font-weight:700;">
            {st.session_state.slides_created}
        </div>
        <div>📊 Slides Created</div>
    </div>
    """, unsafe_allow_html=True)

    

    # ----- PROGRESS SECTION -----
    st.subheader("📈 Daily Performance Trend")

    daily_data = get_daily_activity(st.session_state.user_email)

    if daily_data:

        dates = [str(row[0]) for row in daily_data]
        totals = [row[1] for row in daily_data]

        fig, ax = plt.subplots(figsize=(1.5, 1))  # SMALL GRAPH

        ax.plot(dates, totals, marker="o", linewidth=1)

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        ax.set_xlabel("")
        ax.set_ylabel("")

        plt.xticks(rotation=45, fontsize=3)
        plt.yticks(fontsize=3)

        st.pyplot(fig, use_container_width=False)

    else:
        st.info("No activity yet.")
    
    # ----- ICON GRID -----
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown('<div class="icon-card">', unsafe_allow_html=True)
        st.image("assets/icons/home.svg", width=60)
        if st.button("Home"):
            st.session_state.page = "Dashboard"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="icon-card">', unsafe_allow_html=True)
        st.image("assets/icons/tutor.svg", width=60)
        if st.button("Tutor"):
            st.session_state.page = "Tutor"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with c3:
        st.markdown('<div class="icon-card">', unsafe_allow_html=True)
        st.image("assets/icons/quiz.svg", width=60)
        if st.button("Quiz"):
            st.session_state.page = "Quiz"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with c4:
        st.markdown('<div class="icon-card">', unsafe_allow_html=True)
        st.image("assets/icons/slides.svg", width=60)
        if st.button("Slides"):
            st.session_state.page = "Slides"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

# ================= ROUTER =================
elif st.session_state.page == "Tutor":
    tutor_page()

elif st.session_state.page == "Quiz":
    quiz_page()

elif st.session_state.page == "Slides":
    slides_page()
elif st.session_state.page == "Profile":
    st.title("👤 Profile")

    st.write("**Email:**", st.session_state.user_email)

    col1, col2, col3 = st.columns(3)

    col1.metric("Topics Learned", st.session_state.topics_learned)
    col2.metric("Quizzes Taken", st.session_state.quizzes_taken)
    col3.metric("Slides Created", st.session_state.slides_created)