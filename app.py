
import streamlit as st
import pandas as pd
import plotly.express as px

from datetime import date
from database import (
    init_db,
    add_task,
    get_tasks,
    update_task_status,
    delete_task,
    edit_task
)

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="StudyFlow | Student Productivity Dashboard",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database
init_db()

# =========================================================
# CUSTOM STYLING
# =========================================================

st.markdown("""
<style>
    .main {
        background-color: #f7f9fc;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    [data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #e6eaf0;
    }

    [data-testid="stMetricValue"] {
        color: #2563eb;
        font-weight: bold;
    }

    h1, h2, h3 {
        color: #172554;
    }

    div.stButton > button {
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

st.sidebar.title("📚 StudyFlow")
st.sidebar.caption("Student Productivity Dashboard")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Task Manager"]
)

st.sidebar.divider()

st.sidebar.info(
    "Organize your studies. Track your progress. "
    "Achieve your goals."
)

st.sidebar.caption("Built with Python, Streamlit and SQLite")

# =========================================================
# FETCH TASKS
# =========================================================

tasks = get_tasks()

columns = [
    "ID",
    "Title",
    "Subject",
    "Due Date",
    "Priority",
    "Status",
    "Created At"
]

df = pd.DataFrame(tasks, columns=columns)

if not df.empty:
    df["Due Date"] = pd.to_datetime(
        df["Due Date"],
        errors="coerce"
    ).dt.date

# =========================================================
# DASHBOARD PAGE
# =========================================================

if page == "Dashboard":

    st.title("Welcome to StudyFlow 👋")

    st.write(
        "Your personal space to organize and track your studies."
    )

    st.divider()

    # -----------------------------------------------------
    # CALCULATE STATISTICS
    # -----------------------------------------------------

    total_tasks = len(df)

    if not df.empty:

        completed = len(
            df[df["Status"] == "Completed"]
        )

        pending = len(
            df[df["Status"] == "Pending"]
        )

        overdue = len(
            df[
                (df["Due Date"] < date.today()) &
                (df["Status"] != "Completed")
            ]
        )

        due_today = len(
            df[
                (df["Due Date"] == date.today()) &
                (df["Status"] != "Completed")
            ]
        )

        progress = (
            completed / total_tasks * 100
            if total_tasks > 0 else 0
        )

    else:

        completed = 0
        pending = 0
        overdue = 0
        due_today = 0
        progress = 0

    # -----------------------------------------------------
    # STATISTICS CARDS
    # -----------------------------------------------------

    st.subheader("📊 Your Study Overview")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Total Tasks", total_tasks)
    col2.metric("Completed", completed)
    col3.metric("Pending", pending)
    col4.metric("Overdue", overdue)
    col5.metric("Due Today", due_today)

    st.divider()

    # -----------------------------------------------------
    # STUDY PROGRESS
    # -----------------------------------------------------

    st.subheader("🎯 Overall Study Progress")

    progress_col1, progress_col2 = st.columns([3, 1])

    with progress_col1:

        st.progress(int(progress))

        st.caption("Your task completion progress")

    with progress_col2:

        st.metric(
            "Completion Rate",
            f"{progress:.1f}%"
        )

    st.divider()

    # =====================================================
    # DASHBOARD CONTENT
    # =====================================================

    if not df.empty:

        # -------------------------------------------------
        # TASK ALERTS
        # -------------------------------------------------

        st.subheader("🔔 Task Alerts")

        if overdue > 0:

            st.error(
                f"You have {overdue} overdue task(s). "
                "Review them in Task Manager."
            )

        else:

            st.success("You have no overdue tasks!")

        if due_today > 0:

            st.warning(
                f"You have {due_today} task(s) due today."
            )

        st.divider()

        # -------------------------------------------------
        # STUDY ANALYTICS
        # -------------------------------------------------

        st.subheader("📈 Study Analytics")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("**Task Status Distribution**")

            status_counts = df["Status"].value_counts()

            fig = px.pie(
                names=status_counts.index,
                values=status_counts.values,
                hole=0.55,
                title="Task Completion"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            st.markdown("**Priority Distribution**")

            priority_counts = df["Priority"].value_counts()

            fig = px.bar(
                x=priority_counts.index,
                y=priority_counts.values,
                labels={
                    "x": "Priority",
                    "y": "Number of Tasks"
                },
                title="Tasks by Priority",
                text=priority_counts.values
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.divider()

        # -------------------------------------------------
        # TASKS DUE TODAY
        # -------------------------------------------------

        st.subheader("📅 Tasks Due Today")

        today_tasks = df[
            (df["Due Date"] == date.today()) &
            (df["Status"] != "Completed")
        ]

        if today_tasks.empty:

            st.info("No pending tasks due today!")

        else:

            st.dataframe(
                today_tasks[
                    [
                        "Title",
                        "Subject",
                        "Priority",
                        "Status"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

        st.divider()

        # -------------------------------------------------
        # OVERDUE TASKS
        # -------------------------------------------------

        st.subheader("⚠️ Overdue Tasks")

        overdue_tasks = df[
            (df["Due Date"] < date.today()) &
            (df["Status"] != "Completed")
        ].sort_values("Due Date")

        if overdue_tasks.empty:

            st.success("No overdue tasks!")

        else:

            st.dataframe(
                overdue_tasks[
                    [
                        "Title",
                        "Subject",
                        "Due Date",
                        "Priority",
                        "Status"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

        st.divider()

        # -------------------------------------------------
        # UPCOMING TASKS
        # -------------------------------------------------

        st.subheader("🗓️ Upcoming Tasks")

        upcoming = df[
            (df["Due Date"] > date.today()) &
            (df["Status"] != "Completed")
        ].sort_values("Due Date")

        if upcoming.empty:

            st.info("No upcoming pending tasks.")

        else:

            st.dataframe(
                upcoming[
                    [
                        "Title",
                        "Subject",
                        "Due Date",
                        "Priority",
                        "Status"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

        st.divider()

        # -------------------------------------------------
        # RECENTLY CREATED TASKS
        # -------------------------------------------------

        st.subheader("🕒 Recently Created Tasks")

        recent_tasks = df.copy()

        recent_tasks["Created At"] = pd.to_datetime(
            recent_tasks["Created At"],
            errors="coerce"
        )

        recent_tasks = recent_tasks.sort_values(
            "Created At",
            ascending=False
        ).head(5)

        st.dataframe(
            recent_tasks[
                [
                    "Title",
                    "Subject",
                    "Created At",
                    "Priority",
                    "Status"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "Your dashboard is empty. "
            "Go to Task Manager to add your first study task!"
        )

        st.write(
            "Start organizing your studies with StudyFlow! 🚀"
        )


# =========================================================
# TASK MANAGER PAGE
# =========================================================

elif page == "Task Manager":

    st.title("📝 Task Manager")

    st.write(
        "Create, search, edit, and manage your study activities."
    )

    st.divider()

    # -----------------------------------------------------
    # ADD NEW TASK
    # -----------------------------------------------------

    st.subheader("➕ Add New Task")

    with st.form("add_task_form"):

        title = st.text_input("Task Title")

        subject = st.selectbox(
            "Subject",
            [
                "Python",
                "Data Structures",
                "Database Management",
                "Artificial Intelligence",
                "Machine Learning",
                "Web Development",
                "Other"
            ]
        )

        due_date = st.date_input(
            "Due Date",
            min_value=date.today()
        )

        priority = st.selectbox(
            "Priority",
            ["Low", "Medium", "High"]
        )

        submitted = st.form_submit_button(
            "Add Task",
            use_container_width=True
        )

        if submitted:

            if title.strip():

                add_task(
                    title.strip(),
                    subject,
                    due_date.isoformat(),
                    priority
                )

                st.success("Task added successfully!")

                st.rerun()

            else:

                st.error("Please enter a task title.")

    st.divider()

    # -----------------------------------------------------
    # SEARCH AND FILTER TASKS
    # -----------------------------------------------------

    st.subheader("🔍 Search and Filter Tasks")

    all_tasks = get_tasks()

    if all_tasks:

        task_df = pd.DataFrame(
            all_tasks,
            columns=columns
        )

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            search_query = st.text_input(
                "Search by title or subject",
                placeholder="Enter a keyword..."
            )

        with col2:

            subjects = ["All"] + sorted(
                task_df["Subject"].dropna().unique().tolist()
            )

            selected_subject = st.selectbox(
                "Filter by Subject",
                subjects
            )

        with col3:

            selected_priority = st.selectbox(
                "Filter by Priority",
                ["All", "Low", "Medium", "High"]
            )

        with col4:

            selected_status = st.selectbox(
                "Filter by Status",
                ["All", "Pending", "Completed"]
            )

        filtered_df = task_df.copy()

        if search_query:

            filtered_df = filtered_df[
                filtered_df["Title"].str.contains(
                    search_query,
                    case=False,
                    na=False
                ) |
                filtered_df["Subject"].str.contains(
                    search_query,
                    case=False,
                    na=False
                )
            ]

        if selected_subject != "All":

            filtered_df = filtered_df[
                filtered_df["Subject"] == selected_subject
            ]

        if selected_priority != "All":

            filtered_df = filtered_df[
                filtered_df["Priority"] == selected_priority
            ]

        if selected_status != "All":

            filtered_df = filtered_df[
                filtered_df["Status"] == selected_status
            ]

        st.caption(
            f"Showing {len(filtered_df)} of {len(task_df)} tasks"
        )

        if filtered_df.empty:

            st.info("No tasks match your search or filters.")

        else:

            st.dataframe(
                filtered_df[
                    [
                        "Title",
                        "Subject",
                        "Due Date",
                        "Priority",
                        "Status"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

        st.divider()

        # -------------------------------------------------
        # EDIT EXISTING TASK
        # -------------------------------------------------

        st.subheader("✏️ Edit Existing Task")

        task_options = {
            f"{task[1]} (ID: {task[0]})": task
            for task in all_tasks
        }

        selected_task_label = st.selectbox(
            "Choose a task to edit",
            list(task_options.keys()),
            key="edit_task_selection"
        )

        selected_task = task_options[selected_task_label]

        (
            task_id,
            old_title,
            old_subject,
            old_due,
            old_priority,
            old_status,
            created
        ) = selected_task

        with st.form("edit_task_form"):

            edited_title = st.text_input(
                "Task Title",
                value=old_title
            )

            subject_options = [
                "Python",
                "Data Structures",
                "Database Management",
                "Artificial Intelligence",
                "Machine Learning",
                "Web Development",
                "Other"
            ]

            subject_index = (
                subject_options.index(old_subject)
                if old_subject in subject_options
                else 0
            )

            edited_subject = st.selectbox(
                "Subject",
                subject_options,
                index=subject_index
            )

            edited_due_date = st.date_input(
                "Due Date",
                value=pd.to_datetime(old_due).date()
            )

            priority_options = [
                "Low",
                "Medium",
                "High"
            ]

            priority_index = (
                priority_options.index(old_priority)
                if old_priority in priority_options
                else 0
            )

            edited_priority = st.selectbox(
                "Priority",
                priority_options,
                index=priority_index
            )

            save_edit = st.form_submit_button(
                "Save Changes",
                use_container_width=True
            )

            if save_edit:

                if edited_title.strip():

                    edit_task(
                        task_id,
                        edited_title.strip(),
                        edited_subject,
                        edited_due_date.isoformat(),
                        edited_priority
                    )

                    st.success(
                        "Task updated successfully!"
                    )

                    st.rerun()

                else:

                    st.error(
                        "Task title cannot be empty."
                    )

        st.divider()

        # -------------------------------------------------
        # UPDATE TASK STATUS
        # -------------------------------------------------

        st.subheader("🔄 Update Task Status")

        status_task_label = st.selectbox(
            "Choose a task",
            list(task_options.keys()),
            key="status_task_selection"
        )

        status_task = task_options[status_task_label]

        status_task_id = status_task[0]
        current_status = status_task[5]

        new_status = st.selectbox(
            "New Status",
            ["Pending", "Completed"],
            index=0 if current_status == "Pending" else 1,
            key="new_task_status"
        )

        if st.button(
            "Save Status",
            use_container_width=True
        ):

            update_task_status(
                status_task_id,
                new_status
            )

            st.success(
                "Task status updated successfully!"
            )

            st.rerun()

        st.divider()

        # -------------------------------------------------
        # DELETE TASK
        # -------------------------------------------------

        st.subheader("🗑️ Delete Task")

        delete_task_label = st.selectbox(
            "Choose a task to delete",
            list(task_options.keys()),
            key="delete_task_selection"
        )

        delete_selected_task = task_options[
            delete_task_label
        ]

        if st.button(
            "Delete Selected Task",
            type="secondary",
            use_container_width=True
        ):

            delete_task(
                delete_selected_task[0]
            )

            st.success("Task deleted successfully!")

            st.rerun()

    else:

        st.info(
            "No tasks available. Add your first task above!"
        )

# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "📚 StudyFlow | Built with Python, Streamlit, Pandas, "
    "Plotly and SQLite"
)
