import streamlit as st
from planner import build_schedule

st.set_page_config(page_title="Timeline Daily Planner", layout="centered")
st.title("Timeline Daily Planner")

if "tasks" not in st.session_state:
    st.session_state.tasks = []

start_time = st.text_input("Start time (HH:MM)", value="12:00")

col1, col2, col3 = st.columns([3, 2, 1])
with col1:
    task_name = st.text_input("Task name", placeholder="e.g., piano")
with col2:
    task_minutes = st.text_input("Minutes", placeholder="e.g., 20")
with col3:
    st.write("")
    st.write("")
    add_clicked = st.button("Add task")

if add_clicked:
    st.session_state.tasks.append((task_name, task_minutes))

if st.session_state.tasks:
    st.subheader("Tasks in list")
    for idx, (name, mins) in enumerate(st.session_state.tasks, start=1):
        label_name = name.strip() if str(name).strip() else "(blank)"
        st.write(f"{idx}. {label_name} — {mins} min")

    if st.button("Clear list"):
        st.session_state.tasks = []
        st.rerun()

if st.button("Build Schedule", type="primary"):
    try:
        result = build_schedule(start_time, st.session_state.tasks)
        st.subheader("Your Timeline")
        for block in result["blocks"]:
            st.write(
                f"**{block['start']} - {block['end']}** | {block['task']} ({block['minutes']} min)"
            )
        st.success(
            f"Total time: {result['total_minutes']} min | Finishes at {result['end_time']}"
        )
    except ValueError as err:
        st.error(str(err))
