import streamlit as st
from planner import build_schedule, parse_start_time

st.set_page_config(page_title="Timeline Daily Planner", layout="centered")
st.title("Timeline Daily Planner")

if "tasks" not in st.session_state:
    st.session_state.tasks = []

start_time = st.text_input("Start time (HH:MM, 0-12:0-59)", value="12:00")

# Validate start_time right away so the user sees an error immediately
try:
    parse_start_time(start_time)
except ValueError as err:
    st.error(str(err))

col1, col2, col3, col4 = st.columns([3, 1.5, 1.5, 1])
with col1:
    task_name = st.text_input("Task name", placeholder="e.g., piano")
with col2:
    unit = st.selectbox("Unit", ["Minutes", "Hours"])
with col3:
    placeholder = "e.g., 20" if unit == "Minutes" else "e.g., 1.5"
    task_duration = st.text_input(unit, placeholder=placeholder)
with col4:
    st.write("")
    st.write("")
    add_clicked = st.button("Add task")

if add_clicked:
    clean_name = task_name.strip()
    if not clean_name:
        st.error("Enter a task name before adding.")
    else:
        try:
            raw_val = float(task_duration)
            if raw_val <= 0:
                st.error("Invalid duration: must be greater than 0.")
            elif unit == "Minutes" and not raw_val.is_integer():
                st.error("Invalid duration: minutes must be a whole number.")
            else:
                mins = int(round(raw_val * 60)) if unit == "Hours" else int(raw_val)
                if any(existing_name.lower() == clean_name.lower() for existing_name, _ in st.session_state.tasks):
                    st.warning(f"'{clean_name}' is already in the list.")
                else:
                    st.session_state.tasks.append((clean_name, mins))
        except ValueError:
            st.error("Invalid duration: enter a valid number.")

if st.session_state.tasks:
    st.subheader("Tasks in list")
    for idx, (name, mins) in enumerate(st.session_state.tasks):
        row_col1, row_col2 = st.columns([5, 1])
        with row_col1:
            st.write(f"{idx + 1}. {name} — {mins} min")
        with row_col2:
            if st.button("Remove", key=f"remove_{idx}"):
                st.session_state.tasks.pop(idx)
                st.rerun()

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

        schedule_lines = [
            f"{block['start']} - {block['end']} | {block['task']} ({block['minutes']} min)"
            for block in result["blocks"]
        ]
        schedule_lines.append(
            f"Total: {result['total_minutes']} min | Finishes at {result['end_time']}"
        )
        st.caption("Copy your schedule:")
        st.code("\n".join(schedule_lines), language=None)
    except ValueError as err:
        st.error(str(err))
