import streamlit as st
from datetime import datetime

st.set_page_config(page_title="To-Do List", page_icon="📝")

st.title("📝 To-Do List with Date & Time")

# Initialize session state
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Add Task
task = st.text_input("Enter your task")

if st.button("➕ Add Task"):
    if task.strip():
        now = datetime.now()

        st.session_state.tasks.append({
            "task": task,
            "date": now.strftime("%d-%m-%Y"),
            "time": now.strftime("%I:%M:%S %p"),
            "completed": False
        })

        st.success("Task Added Successfully!")
    else:
        st.warning("Please enter a task.")

st.divider()

# Display Tasks
st.subheader("📋 Your Tasks")

if len(st.session_state.tasks) == 0:
    st.info("No tasks available.")

for i, item in enumerate(st.session_state.tasks):

    col1, col2 = st.columns([6,1])

    with col1:
        completed = st.checkbox(
            f"**{item['task']}**\n\n📅 {item['date']} | 🕒 {item['time']}",
            value=item["completed"],
            key=f"task_{i}"
        )
        st.session_state.tasks[i]["completed"] = completed

    with col2:
        if st.button("🗑️", key=f"delete_{i}"):
            st.session_state.tasks.pop(i)
            st.rerun()

st.divider()

# Summary
total = len(st.session_state.tasks)
completed = sum(task["completed"] for task in st.session_state.tasks)
remaining = total - completed

st.subheader("📊 Summary")

c1, c2, c3 = st.columns(3)

c1.metric("Total", total)
c2.metric("Completed", completed)
c3.metric("Remaining", remaining)