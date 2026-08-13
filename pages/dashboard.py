import streamlit as st

st.set_page_config(
    page_title="Dashboard - AI Digital Twin",
    page_icon="🤖",
    layout="wide"
)

# ---------- DARK THEME ----------
st.html("""
<style>

[data-testid="stAppViewContainer"] {
    background-color: #050505;
    color: white;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
}

/* Title */
.dashboard-title {
    font-size: 42px;
    font-weight: 800;
    color: white;
}

.dashboard-title span {
    color: #00e5ff;
}

.subtitle {
    color: #9fb3b8;
    font-size: 17px;
    margin-bottom: 35px;
}

/* Cards */
.card {
    background: #0b1012;
    border: 1px solid #164952;
    border-radius: 18px;
    padding: 25px;
    text-align: center;
    min-height: 150px;
}

.card:hover {
    border-color: #00e5ff;
    box-shadow: 0 0 20px rgba(0,229,255,0.15);
}

.card-icon {
    font-size: 38px;
}

.card-title {
    color: #00e5ff;
    font-size: 20px;
    font-weight: 700;
    margin-top: 10px;
}

.card-text {
    color: #aebfc3;
    font-size: 14px;
    margin-top: 8px;
}

/* Section */
.section-title {
    color: #00e5ff;
    font-size: 25px;
    font-weight: 700;
    margin-top: 35px;
    margin-bottom: 20px;
}

</style>
""")

# ---------- HEADER ----------

st.html("""
<div class="dashboard-title">
    🤖 AI Digital Twin <span>Dashboard</span>
</div>

<div class="subtitle">
    Manage your daily activities and improve your productivity.
</div>
""")

# ---------- SUMMARY CARDS ----------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.html("""
    <div class="card">
        <div class="card-icon">📝</div>
        <div class="card-title">Daily Tasks</div>
        <div class="card-text">Manage your daily tasks</div>
    </div>
    """)

with col2:
    st.html("""
    <div class="card">
        <div class="card-icon">🧠</div>
        <div class="card-title">AI Suggestions</div>
        <div class="card-text">Get intelligent suggestions</div>
    </div>
    """)

with col3:
    st.html("""
    <div class="card">
        <div class="card-icon">📊</div>
        <div class="card-title">Productivity</div>
        <div class="card-text">Track your progress</div>
    </div>
    """)

with col4:
    st.html("""
    <div class="card">
        <div class="card-icon">🕒</div>
        <div class="card-title">History</div>
        <div class="card-text">View your task history</div>
    </div>
    """)

# ---------- DAILY TASKS ----------

st.html("""
<div class="section-title">
    📝 My Daily Tasks
</div>
""")

task = st.text_input(
    "Enter your task",
    placeholder="Example: Complete Python assignment"
)

if st.button("➕ Add Task"):

    if task:
        if "tasks" not in st.session_state:
            st.session_state.tasks = []

        st.session_state.tasks.append(task)

        st.success("Task added successfully! ✅")

    else:
        st.warning("Please enter a task.")

# ---------- DISPLAY TASKS ----------

if "tasks" in st.session_state and st.session_state.tasks:

    st.html("""
    <div class="section-title">
        📋 Your Tasks
    </div>
    """)

    for i, task_name in enumerate(st.session_state.tasks):

        st.checkbox(
            task_name,
            key=f"task_{i}"
        )

# ---------- PRODUCTIVITY ----------

st.html("""
<div class="section-title">
    📊 Productivity
</div>
""")

if "tasks" in st.session_state:

    total_tasks = len(st.session_state.tasks)

    completed_tasks = 0

    for i in range(total_tasks):
        if st.session_state.get(f"task_{i}", False):
            completed_tasks += 1

    pending_tasks = total_tasks - completed_tasks

else:

    total_tasks = 0
    completed_tasks = 0
    pending_tasks = 0


col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Tasks", total_tasks)

with col2:
    st.metric("Completed", completed_tasks)

with col3:
    st.metric("Pending", pending_tasks) 
    # ---------- AI SUGGESTIONS ----------

# ---------- AI SUGGESTIONS ----------

st.html("""
<div class="section-title">
    🧠 AI Suggestions
</div>
""")

if "tasks" in st.session_state and st.session_state["tasks"]:

    pending_tasks = []

    for task in st.session_state["tasks"]:

        if isinstance(task, dict):
            if not task.get("completed", False):
                pending_tasks.append(task.get("task", "Unnamed task"))

        else:
            pending_tasks.append(task)

    if pending_tasks:

        first_task = pending_tasks[0]

        st.info(
            f"💡 Focus on your next task: **{first_task}**. "
            "Try working on it for 25–30 minutes without distractions."
        )

    else:

        st.success(
            "🎉 Great job! You have completed all your tasks."
        )

else:

    st.info(
        "📝 Add a task first, and your AI Twin will give you a suggestion."
    )
   # ---------- TASK HISTORY ----------

st.html("""
<div class="section-title">
    🕒 Task History
</div>
""")

if "tasks" in st.session_state and st.session_state.tasks:

    completed_tasks = []

    for i, task in enumerate(st.session_state.tasks):

        if st.session_state.get(f"task_{i}", False):
            completed_tasks.append(task)

    if completed_tasks:

        st.success("✅ Completed Tasks")

        for task in completed_tasks:
            st.write("✅ " + task)

    else:

        st.info("No completed tasks yet.")

else:

    st.info("No tasks available.")
# ---------- AI ASSISTANT ----------

st.html("""
<div class="section-title">
    🤖 AI Digital Twin Assistant
</div>
""")

user_message = st.text_input(
    "Ask your AI Twin",
    placeholder="Example: How can I improve my productivity?"
)

if st.button("💬 Ask AI"):

    if user_message:

        message = user_message.lower()

        if "productivity" in message:
            response = (
                "💡 Try focusing on one task at a time, "
                "take short breaks, and complete your important tasks first."
            )

        elif "study" in message:
            response = (
                "📚 Make a simple study schedule and "
                "study for 25–30 minutes before taking a short break."
            )

        elif "task" in message:
            response = (
                "📝 Start with your most important pending task "
                "and complete it before moving to the next one."
            )

        elif "hello" in message or "hi" in message:
            response = (
                "👋 Hello! I am your AI Digital Twin Assistant. "
                "How can I help you today?"
            )

        else:
            response = (
                "🤖 I suggest focusing on your important tasks, "
                "managing your time wisely, and taking regular breaks."
            )

        st.success(response)

    else:
        st.warning("Please type something first.")