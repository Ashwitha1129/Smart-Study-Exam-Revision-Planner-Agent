import streamlit as st
from agent import StudyAgent

st.set_page_config(page_title="Smart Study Agent", layout="centered")
st.title("Smart Study & Exam Revision Planner Agent")

if "agent" not in st.session_state:
    agent = StudyAgent(daily_hours=3.0)
    agent.add_topic("Neural Networks", "AI", days_left=3, mastery=45, hours_needed=1.5)
    agent.add_topic("SQL Joins & Indexing", "DBMS", days_left=8, mastery=75, hours_needed=1.0)
    agent.add_topic("Process Scheduling", "OS", days_left=4, mastery=55, hours_needed=1.5)
    st.session_state.agent = agent

agent: StudyAgent = st.session_state.agent

# 1. Daily Hours & Add Topic
agent.daily_hours = st.slider("Available Study Hours Today", 1.0, 10.0, agent.daily_hours, 0.5)

with st.expander("Add New Topic"):
    with st.form("add_topic_form", clear_on_submit=True):
        name = st.text_input("Topic Name")
        subject = st.text_input("Subject")
        days_left = st.number_input("Days Left for Exam", min_value=1, max_value=90, value=7)
        mastery = st.slider("Current Mastery (%)", 0, 100, 50)
        hours_needed = st.number_input("Hours Needed", min_value=0.5, max_value=6.0, value=1.0, step=0.5)
        if st.form_submit_button("Add Topic") and name and subject:
            agent.add_topic(name, subject, int(days_left), int(mastery), float(hours_needed))

# 2. Simulate Events (Great for Live Demo & Screenshots)
if agent.topics:
    st.subheader("Simulate Agent Events")
    topic_names = [t.name for t in agent.topics]
    selected = st.selectbox("Select Topic", topic_names)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Mark Session Missed"):
            agent.mark_missed(selected)
    with col2:
        quiz_score = st.number_input("Quiz Score (%)", 0, 100, 40, key="qscore")
        if st.button("Log Quiz Result") and quiz_score < 60:
            agent.record_low_quiz(selected, int(quiz_score))

# 3. Run Agent & Display Plan
plan = agent.plan()

st.subheader("Today's Recommended Study Plan")
if plan["today"]:
    for t in plan["today"]:
        st.write(f"- **{t.name}** ({t.subject}) — {t.hours_needed}h | Mastery: {t.mastery}% | Priority: {t.priority}")
else:
    st.info("No topics fit within today's available hours.")

st.subheader("Deferred / Upcoming Topics")
for t in plan["backlog"]:
    st.write(f"- {t.name} ({t.subject}) — {t.hours_needed}h | Mastery: {t.mastery}% | Priority: {t.priority}")

st.subheader("Agent Decision Log")
for entry in reversed(agent.logs[-8:]):
    st.caption(entry)