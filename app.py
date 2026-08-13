import streamlit as st
if "started" not in st.session_state:
    st.session_state["started"] = False

st.set_page_config(
    page_title="AI Digital Twin Assistant",
    page_icon="🤖",
    layout="wide"
)

# =========================
# BLACK + CYAN DESIGN
# =========================

st.html("""
<style>

[data-testid="stAppViewContainer"] {
    background: #050505;
    color: white;
}

[data-testid="stHeader"] {
    background: rgba(0,0,0,0);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1400px;
}

/* Main Title */
.main-title {
    text-align: center;
    font-size: 52px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 5px;
    text-shadow: 0 0 20px rgba(0,229,255,0.25);
}

.main-title span {
    color: #00e5ff;
}

.subtitle {
    text-align: center;
    color: #9fb3b8;
    font-size: 18px;
    margin-bottom: 40px;
}

/* Hero */
.hero {
    background: linear-gradient(135deg, #071015, #0b1c21);
    border: 1px solid #00e5ff;
    border-radius: 22px;
    padding: 55px 30px;
    text-align: center;
    box-shadow:
        0 0 15px rgba(0,229,255,0.15),
        inset 0 0 25px rgba(0,229,255,0.03);
    margin-bottom: 40px;
}

.hero-icon {
    font-size: 75px;
    margin-bottom: 10px;
    filter: drop-shadow(0 0 12px #00e5ff);
}

.hero-title {
    color: #00e5ff;
    font-size: 32px;
    font-weight: 700;
    margin-bottom: 12px;
}

.hero-text {
    color: #d0dfe2;
    font-size: 17px;
}

/* Section */
.section-title {
    color: #00e5ff;
    font-size: 25px;
    font-weight: 700;
    margin-bottom: 22px;
}

/* Cards */
.feature-card {
    background: #0a1012;
    border: 1px solid #164952;
    border-radius: 18px;
    padding: 28px 18px;
    min-height: 205px;
    text-align: center;
    transition: 0.3s;
    box-shadow: 0 0 12px rgba(0,229,255,0.05);
}

.feature-card:hover {
    border-color: #00e5ff;
    box-shadow: 0 0 22px rgba(0,229,255,0.18);
    transform: translateY(-3px);
}

.feature-icon {
    font-size: 45px;
    margin-bottom: 12px;
}

.feature-title {
    color: #00e5ff;
    font-size: 20px;
    font-weight: 700;
    margin-bottom: 12px;
}

.feature-text {
    color: #aebfc3;
    font-size: 14px;
    line-height: 1.6;
}

/* Button */
.stButton {
    display: flex;
    justify-content: center;
}

.stButton > button {
    background: #00e5ff;
    color: #001014;
    border: none;
    border-radius: 12px;
    font-weight: 700;
    font-size: 16px;
    padding: 12px 30px;
    width: 220px;
    box-shadow: 0 0 18px rgba(0,229,255,0.25);
    transition: 0.3s;
}

.stButton > button:hover {
    background: #00bcd4;
    color: white;
    box-shadow: 0 0 28px rgba(0,229,255,0.4);
}

/* Footer */
.footer {
    text-align: center;
    color: #60777d;
    margin-top: 45px;
    font-size: 13px;
}

</style>
""")

# =========================
# TITLE
# =========================

st.html("""
<div class="main-title">
    AI Digital Twin <span>Assistant</span>
</div>

<div class="subtitle">
    Your Personal AI Companion
</div>
""")

# =========================
# HERO SECTION
# =========================

st.html("""
<div class="hero">

    <div class="hero-icon">🤖</div>

    <div class="hero-title">
        Welcome To Your AI Companion
    </div>

    <div class="hero-text">
        Manage your daily tasks, get intelligent AI suggestions,
        and organize your life smarter.
    </div>

</div>
""")

# =========================
# FEATURES
# =========================

st.html("""
<div class="section-title">
    ✨ What Can Your AI Twin Do?
</div>
""")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.html("""
    <div class="feature-card">
        <div class="feature-icon">📝</div>
        <div class="feature-title">Daily Tasks</div>
        <div class="feature-text">
            Add and organize your daily tasks easily.
        </div>
    </div>
    """)

with col2:
    st.html("""
    <div class="feature-card">
        <div class="feature-icon">🧠</div>
        <div class="feature-title">AI Suggestions</div>
        <div class="feature-text">
            Get smart and personalized suggestions from AI.
        </div>
    </div>
    """)

with col3:
    st.html("""
    <div class="feature-card">
        <div class="feature-icon">📊</div>
        <div class="feature-title">Productivity</div>
        <div class="feature-text">
            Track your activities and improve your productivity.
        </div>
    </div>
    """)

with col4:
    st.html("""
    <div class="feature-card">
        <div class="feature-icon">🕒</div>
        <div class="feature-title">Task History</div>
        <div class="feature-text">
            View and analyze your completed tasks.
        </div>
    </div>
    """)

# =========================
# GET STARTED
# =========================

st.write("")

# ---------------- DASHBOARD ----------------

st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    if st.button("🚀 Get Started"):
        st.session_state["started"] = True

# Dashboard
# Dashboard

if st.session_state["started"]:

    st.markdown(
        """
        <div class="hero">
            <div class="hero-icon">🧠</div>
            <h2>Welcome to Your Dashboard</h2>
            <p>Manage your tasks and improve your productivity.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">📝 Daily Tasks</div>',
        unsafe_allow_html=True
    )

    task = st.text_input(
        "Enter your task",
        placeholder="Example: Complete Python assignment"
    )

    if st.button("➕ Add Task"):
        if task:
            if "tasks" not in st.session_state:
                st.session_state["tasks"] = []

            st.session_state["tasks"].append(
                {"task": task, "completed": False}
            )

            st.success("Task added successfully! ✅")
        else:
            st.warning("Please enter a task.")

    if "tasks" in st.session_state and st.session_state["tasks"]:

        st.markdown(
            '<div class="section-title">📋 Your Tasks</div>',
            unsafe_allow_html=True
        )

        for i, item in enumerate(st.session_state["tasks"]):

            col1, col2 = st.columns([5, 1])

            with col1:
                completed = st.checkbox(
                    item["task"],
                    value=item["completed"],
                    key=f"task_{i}"
                )

                st.session_state["tasks"][i]["completed"] = completed

            with col2:
                if st.button("🗑️", key=f"delete_{i}"):
                    st.session_state["tasks"].pop(i)
                    st.rerun()

    if "tasks" in st.session_state:

        total = len(st.session_state["tasks"])

        completed = sum(
            1 for task in st.session_state["tasks"]
            if task["completed"]
        )

        st.markdown(
            '<div class="section-title">📊 Productivity</div>',
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Tasks", total)

        with col2:
            st.metric("Completed", completed)

        with col3:
            pending = total - completed
            st.metric("Pending", pending)