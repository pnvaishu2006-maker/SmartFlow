import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from agent import get_agent_response, generate_pdf_report
from pathlib import Path
import json
from backend.database import (
    create_database,
    save_activity,
    get_recent_activities,
    get_all_tasks,
    get_task_by_id,
    save_task
)
from modules.email_agent import (
    approve_email_reply,
    send_approved_email
)
from ui.styles import apply_styles
from ui.components import page_header, kpi_cards
# Initialize SQLite database
create_database()
# Page settings
st.set_page_config(
    page_title="SmartFlow",
    page_icon="⚡",
    layout="wide"
)

apply_styles()
# Session State
if "email_draft" not in st.session_state:
    st.session_state.email_draft = ""

if "dataframe" not in st.session_state:
    st.session_state.dataframe = None


# Session State for Navigation
if "page_navigation" not in st.session_state:
    st.session_state["page_navigation"] = "Home"

if "current_page" not in st.session_state:
    st.session_state["current_page"] = st.session_state["page_navigation"]

if "page_history" not in st.session_state:
    st.session_state["page_history"] = []


# Navigate from Quick Access buttons
def navigate_to(page_name):
    current = st.session_state["current_page"]

    if page_name != current:
        st.session_state["page_history"].append(current)

    st.session_state["page_navigation"] = page_name
    st.session_state["current_page"] = page_name


# Track Sidebar Navigation
def navigate_from_sidebar():
    selected = st.session_state["page_navigation"]
    current = st.session_state["current_page"]

    if selected != current:
        st.session_state["page_history"].append(current)
        st.session_state["current_page"] = selected


# Back Button Function
def go_back():
    if st.session_state["page_history"]:
        previous_page = st.session_state["page_history"].pop()

        st.session_state["page_navigation"] = previous_page
        st.session_state["current_page"] = previous_page


# Sidebar Navigation
st.sidebar.title("⚡ SmartFlow")
st.sidebar.write("AI Workflow Automation")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Email Assistant",
        "Data Analyst",
        "Reports",
        "Execution History"
    ],
    key="page_navigation",
    on_change=navigate_from_sidebar
)

# Back Button – Available on Every Page
st.button(
    "← Back",
    key="global_back_button",
    on_click=go_back,
    disabled=len(st.session_state["page_history"]) == 0
)





# HOME PAGE
if page == "Home":

    # Welcome Banner
    page_header(
        "Welcome to your AI workspace",
        "Manage emails, analyze datasets, and generate "
        "professional reports from one place."
    )

    # Dashboard Overview
    st.subheader("Dashboard Overview")

    tasks = get_all_tasks()
    kpi_cards(tasks)


    
    # Quick Access
    st.subheader("Quick Access")

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.markdown("### Email Assistant")
            st.write(
                "Read emails, generate summaries, "
                "and prepare replies with human approval."
            )
            st.caption("Email Management")

            st.button(
                "Open Email Assistant",
                key="open_email",
                use_container_width=True,
                on_click=navigate_to,
                args=("Email Assistant",)
                )

    with col2:
        with st.container(border=True):
            st.markdown("### Data Analyst")
            st.write(
                "Upload CSV datasets, analyze attendance, "
                "and view employee rankings."
            )
            st.caption("Data Analysis")

            st.button(
                "Open Data Analyst",
                key="open_data",
                use_container_width=True,
                on_click=navigate_to,
                args=("Data Analyst",)
                )

    with col3:
        with st.container(border=True):
            st.markdown("### Reports")
            st.write(
                "Generate and download professional "
                "text and PDF reports."
            )
            st.caption("Report Generation")

            st.button(
                "Open Reports",
                key="open_reports",
                use_container_width=True,
                on_click=navigate_to,
                args=("Reports",)
                )

    st.divider()


    
    # Recent Activity
    st.subheader("Recent Activity")

    activities = get_recent_activities(limit=5)

    if activities:

        for activity in activities:

            with st.container(border=True):

                col1, col2 = st.columns([0.12, 0.88])

                with col1:
                    st.markdown("### ⚡")

                with col2:
                    st.markdown(
                        f"**{activity['activity']}**"
                    )
                    st.caption("SmartFlow Activity")

    else:

        with st.container(border=True):
            st.markdown("### Welcome to SmartFlow!")
            st.write(
                "Your recent workflow activities will appear here "
                "after you start using the application."
            )

# EMAIL ASSISTANT PAGE
elif page == "Email Assistant":

    page_header(
        "AI Email Assistant",
        "Manage your inbox, summarize messages, and generate "
        "AI-powered replies with human approval."
    )
    st.divider()

    st.subheader("What would you like SmartFlow to do?")

    instruction = st.text_area(
        "Your instruction",
        placeholder=(
            "Example: Read my latest emails, summarize the first email, "
            "and generate a professional reply."
        ),
        height=130
    )

    st.caption(
        "Describe your email task in natural language. "
        "SmartFlow will plan and execute the required steps."
    )

    # Generate email reply
    if st.button(
        "Run AI Email Assistant",
        type="primary",
        use_container_width=True
    ):

        if instruction.strip():

            with st.spinner("SmartFlow AI Agent is processing..."):

                result = get_agent_response(instruction)

            # Save workflow execution to SQLite
            save_task(
                task_name="Email Assistant",
                user_instruction=instruction,
                status="Success" if result.get("success") else "Failed",
                result=json.dumps(result, default=str)
            )

            if result["success"]:

                st.success(result["message"])

                 # Record completed workflow activity
                task_names = [
                    task.get("tool", "Unknown task")
                    for task in result.get("result", [])
                ]

                activity = (
                    "Email Assistant completed: "
                    + ", ".join(task_names)
                    )
                save_activity(activity)
                for task in result["result"]:

                    st.subheader(f"Task: {task['tool']}")

                    # Display emails
                    if task["tool"] == "read_emails":

                        emails = task["output"]

                        if isinstance(emails, list) and emails:

                            st.success(f"{len(emails)} emails retrieved successfully")

                            for index, email in enumerate(emails, start=1):

                                with st.expander(
                                    f"✉️ {email.get('subject', 'No Subject')}",
                                    expanded=False
                                ):

                                    col1, col2 = st.columns([1, 1])

                                    with col1:
                                        st.markdown("**Sender**")
                                        st.write(email.get("sender", "Unknown"))

                                    with col2:
                                        st.markdown("**Received Date**")
                                        st.write(email.get("date", "Not available"))

                                    st.divider()

                                    st.markdown("**Message Content**")
                                    st.write(
                                        email.get(
                                            "body",
                                            "No content available."
                                        )
                                    )

                        else:
                            st.info("No emails found.")  

                    # Display email summary
                    elif task["tool"] == "summarize_email":

                        with st.container(border=True):

                            st.markdown("### Email Summary")

                            st.write(task["output"])

                    # Store generated email reply
                    elif task["tool"] == "generate_email_reply":

                        reply = task["output"]

                        if isinstance(reply, dict) and reply.get("status") == "success":

                            st.session_state.email_draft = reply.copy()
                            st.session_state.email_approved_draft = None
                            st.session_state.email_reply_body = reply.get("body", "")
                            st.session_state.email_send_result = None

                        else:
                            st.warning("Could not generate the email reply.")

                    # Display other task outputs
                    else:

                        with st.expander("View Task Details"):
                            st.json(task["output"])

            else:

                st.error(result["message"])
                st.write("Error:", result["error"])

        else:

            st.warning("Please enter your instruction.")

    # Display generated email draft
    if st.session_state.get("email_draft"):

        draft = st.session_state.email_draft

        st.divider()

        with st.container(border=True):

            st.subheader("Generated Email Reply")

            st.markdown("**Recipient**")
            st.write(draft.get("recipient"))

            st.markdown("**Subject**")
            st.write(draft.get("subject"))

            st.markdown("**Review and Edit Your Reply**")

            edited_body = st.text_area(
                "Email Message",
                key="email_reply_body",
                height=220,
                help="Review the AI-generated reply and make any changes before approving."
            )

        # Human approval
        if st.button(
            "Approve Email Reply",
            type="primary",
            use_container_width=True
        ):

            updated_draft = draft.copy()
            updated_draft["body"] = edited_body

            approved_draft = approve_email_reply(
                updated_draft,
                True
            )

            st.session_state.email_approved_draft = approved_draft
            st.session_state.email_send_result = None

            if approved_draft["approval"]:
                st.success("Email reply approved successfully!")
            else:
                st.error("Email approval failed.")

        # Send only after approval
        if st.session_state.get("email_approved_draft"):

            approved_draft = st.session_state.email_approved_draft

            if approved_draft["approval"]:

                st.info("Human approval received. You can now send this email.")

                if st.button(
                    "Send Approved Email",
                    type="primary",
                    use_container_width=True
                ):

                    with st.spinner("Sending approved email..."):

                        send_result = send_approved_email(
                            recipient=approved_draft["recipient"],
                            subject=approved_draft["subject"],
                            body=approved_draft["body"],
                            approval=approved_draft["approval"]
                        )

                    st.session_state.email_send_result = send_result

        # Display sending result
        if st.session_state.get("email_send_result"):

            send_result = st.session_state.email_send_result

            if send_result["status"] == "sent":

                st.success(send_result["message"])

            else:

                st.error(send_result["message"])

# DATA ANALYST PAGE

elif page == "Data Analyst":

    page_header(
        "AI Data Analyst",
        "Upload, validate, explore, and analyze your datasets "
        "with SmartFlow AI."
    )

    st.divider()

    st.subheader("Upload Your Dataset")

    st.write(
        "Choose an attendance CSV file to begin exploring "
        "and analyzing your data."
    )

    with st.container(border=True):

        uploaded_file = st.file_uploader(
            "Choose CSV File",
            type=["csv"],
            help="Upload a CSV containing Employee, Present, Total, and Attendance columns."
        )

        st.caption(
            "Required columns: Employee, Present, Total, Attendance"
        )
    
    if uploaded_file is not None:
        # Reset previous upload before validating the new file
        st.session_state.dataframe = None
        st.session_state.pop("uploaded_file_path", None)
        try:
            df = pd.read_csv(uploaded_file)
            required_columns = [
                "Employee", "Present", "Total", "Attendance"
            ]
            missing_columns = [
                col for col in required_columns
                if col not in df.columns
            ]
            if missing_columns:
                st.error(f"Missing columns: {missing_columns}")
            else:
                numeric_columns = ["Present", "Total", "Attendance"]
                for col in numeric_columns:
                    df[col] = pd.to_numeric(
                        df[col], errors="coerce"
                    )
                if df[required_columns].isnull().any().any():
                    st.error("Invalid or missing attendance values found.")
                elif (df["Total"] <= 0).any():
                    st.error("Total working days must be greater than zero.")
                elif ((df["Present"] < 0) | (df["Present"] > df["Total"])).any():
                    st.error("Present days must be between 0 and Total days.")
                elif ((df["Attendance"] < 0) | (df["Attendance"] > 100)).any():
                    st.error("Attendance must be between 0 and 100.")
                elif (
                    (df["Attendance"] - (df["Present"] / df["Total"] * 100))
                    .abs() > 0.1
                ).any():
                    st.error("Attendance percentage does not match Present and Total days.")
                else:
                    upload_dir = Path("data/uploads")
                    upload_dir.mkdir(parents=True, exist_ok=True)
                    safe_filename = Path(uploaded_file.name).name
                    saved_file_path = upload_dir / safe_filename
                    with open(saved_file_path, "wb") as file:
                        file.write(uploaded_file.getvalue())
                        st.session_state.dataframe = df
                        st.session_state.uploaded_file_path = str(saved_file_path)
                        st.success(
                            f"'{safe_filename}' uploaded and validated successfully!"
                        )
        except Exception as e:
            st.error(f"Unable to read file: {e}")


    if st.session_state.dataframe is not None:

        df = st.session_state.dataframe

        tab1, tab2, tab3 = st.tabs(
            ["Data Preview", "Data Summary", "AI Analysis"]
        )

        with tab1:

            st.subheader("Dataset Preview")

            st.caption(
                f"Displaying {len(df)} employee records "
                f"across {len(df.columns)} columns."
            )

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.divider()

            csv_data = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="⬇️ Download Dataset",
                data=csv_data,
                file_name="smartflow_dataset.csv",
                mime="text/csv"
            )
        with tab2:

            st.subheader("📊 Dataset Overview")

            # Dataset metrics
            col1, col2, col3 = st.columns(3)

            with col1:
                with st.container(border=True):
                    st.metric("Total Records", len(df))

            with col2:
                with st.container(border=True):
                    st.metric("Total Columns", len(df.columns))

            with col3:
                with st.container(border=True):
                    st.metric(
                        "Missing Values",
                        int(df.isnull().sum().sum())
                    )

            st.divider()

            # Column information
            st.divider()
            st.subheader("Column Details")
            st.caption(
                "Overview of dataset columns, their data types, "
                "and available records."
            )

            column_info = pd.DataFrame({
                "Column Name": df.columns,
                "Data Type": df.dtypes.astype(str).values,
                "Non-Null Values": df.notnull().sum().values
            })

            st.dataframe(
                column_info,
                use_container_width=True,
                hide_index=True
            )

            st.divider()

            # Statistical summary
            st.subheader("📈 Statistical Summary")

            st.dataframe(
                df.describe().round(2),
                use_container_width=True
            )

        with tab3:

            st.subheader("AI-Powered Data Analysis")

            st.caption(
                "Ask SmartFlow to analyze attendance patterns, "
                "identify low-performing records, and generate insights."
            )

            question = st.text_area(
                "What would you like to analyze?",
                placeholder=(
                    "Example: Analyze employees whose attendance "
                    "is below 75% and identify the highest performer."
                ),
                height=120
            )

            if st.button(
                "Run AI Analysis",
                type="primary",
                use_container_width=True
            ):

                if not question.strip():
                    st.warning("Please enter an analysis request.")

                elif not st.session_state.get("uploaded_file_path"):
                    st.warning("Please upload a CSV file first.")

                else:
                    with st.spinner("SmartFlow AI is analyzing your data..."):

                        try:
                            result = get_agent_response(
                                question,
                                context={
                                    "file_path": st.session_state.uploaded_file_path,
                                    "question": question
                                }
                            )

                            st.session_state.data_analysis_result = result

                        except Exception as e:

                            save_task(
                                task_name="Data Analyst",
                                user_instruction=question,
                                status="Failed",
                                result=str(e)
                            )

                            st.error(f"AI Analysis failed: {e}")

                        else:

                            save_task(
                                task_name="Data Analyst",
                                user_instruction=question,
                                status="Success" if result.get("success") else "Failed",
                                result=json.dumps(result, default=str)
                            )

            
            if st.session_state.get("data_analysis_result"):
                result = st.session_state.data_analysis_result
                if result.get("success"):

                    st.success("Analysis completed successfully!")

                    # Record completed data analysis activity
                    activity = "Data Analyst: AI data analysis completed"
                    save_activity(activity)
                    # Extract analysis output
                    task_result = result["result"][0]["output"]
                    analysis = task_result["analysis"]
                    st.divider()

                    st.subheader("Attendance Overview")

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        with st.container(border=True):
                            st.metric(
                                "Average Attendance",
                                f'{analysis["average"]:.1f}%'
                            )

                    with col2:
                        with st.container(border=True):
                            st.metric(
                                "Highest Attendance",
                                analysis["highest_employee"]
                            )

                    with col3:
                        with st.container(border=True):
                            st.metric(
                                "Lowest Attendance",
                                analysis["lowest_employee"]
                            )

                    st.divider()

                    # Employees below 75%
                    st.divider()

                    st.subheader("Employees Below 75% Attendance")

                    st.caption(
                        "Employees who need attention based on "
                        "the 75% attendance threshold."
                    )

                    filtered_employees = analysis["filtered_employees"]

                    if filtered_employees:

                        below_df = pd.DataFrame(filtered_employees)

                        st.dataframe(
                            below_df,
                            use_container_width=True,
                            hide_index=True
                        )

                    else:
                        st.success(
                            "No employees are below 75% attendance."
                        )

                    st.divider()

                    # Employee attendance ranking
                    st.subheader("Employee Attendance Ranking")

                    st.caption(
                        "Employees ranked according to their "
                        "attendance percentage."
                    )

                    ranking_df = pd.DataFrame(analysis["ranking"])

                    st.dataframe(
                        ranking_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    # Attendance chart
                    st.subheader("Attendance Performance Chart")

                    st.caption(
                        "Visual comparison of attendance percentages "
                        "across employees."
                    )

                    if not ranking_df.empty:

                        st.bar_chart(
                            ranking_df,
                            x="Employee",
                            y="Attendance"
                        )

                    # Download analysis
                    st.download_button(
                        "Download Attendance Analysis",
                        data=ranking_df.to_csv(index=False).encode("utf-8"),
                        file_name="attendance_analysis.csv",
                        mime="text/csv",
                        use_container_width=True
                    )
                else:
                    st.error(result.get("message", "Analysis failed."))
                    st.write(result.get("error"))


        st.download_button(
            "Download CSV Data",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="smartflow_data.csv",
            mime="text/csv"
        )

    else:
        st.info("Please upload a CSV file to begin.")


# REPORTS PAGE

elif page == "Reports":

    page_header(
        "Reports",
        "Generate, view, and download detailed reports "
        "from your analyzed datasets."
    )

    st.divider()

    
    # Text report
    st.subheader("Text Report")

    st.caption(
        "Generate a text-based summary containing dataset "
        "details and statistical information."
    )

    with st.container(border=True):

        if st.button(
            "Generate Text Report",
            type="primary",
            use_container_width=True
        ):

            if st.session_state.dataframe is not None:

                df = st.session_state.dataframe

                report = f"""SMARTFLOW DATA REPORT

Total Rows: {len(df)}
Total Columns: {len(df.columns)}

Column Names:
{list(df.columns)}

Data Summary:
{df.describe().to_string()}
"""

            st.session_state.report = report

            st.success("Text report generated successfully!")

            # Record text report activity
    
            activity = "Reports: Text report generated successfully"
            save_activity(activity)

            # Save text report execution history
            save_task(
                task_name="Text Report",
                user_instruction="Generate text report for uploaded dataset",
                status="Success",
                result=report
            )

            st.text_area(
                "Generated Text Report",
                st.session_state.report,
                height=300
            )

            st.download_button(
                label="Download Text Report",
                data=st.session_state.report,
                file_name="smartflow_data_report.txt",
                mime="text/plain",
                use_container_width=True
            )

        else:

            # Save failed text report execution
            save_task(
                task_name="Text Report",
                user_instruction="Generate text report for uploaded dataset",
                status="Failed",
                result="No dataset uploaded."
            )

            st.warning("Upload data in Data Analyst first.")

            # Save failed text report execution
            save_task(
                task_name="Text Report",
                user_instruction="Generate text report for uploaded dataset",
                status="Failed",
                result="No dataset uploaded."
            )

            st.warning("Upload data in Data Analyst first.")

    # PDF report
    st.divider()

    st.subheader("AI Attendance PDF Report")

    st.caption(
        "Generate a professional PDF report using the "
        "results of your completed AI attendance analysis."
    )

    if st.button(
        "Generate PDF Report",
        type="primary",
        use_container_width=True
    ):

        analysis_result = st.session_state.get(
            "data_analysis_result"
        )

        if not analysis_result:
            st.warning(
                "Please run AI Analysis in Data Analyst first."
            )

        elif not analysis_result.get("success"):
            st.error("Previous AI analysis was unsuccessful.")

        else:

            with st.spinner("Generating PDF report..."):

                try:

                    task_output = analysis_result["result"][0]["output"]

                    pdf_result = generate_pdf_report(task_output)

                    st.session_state.pdf_report_result = pdf_result

                    st.success(
                        pdf_result["message"]
                    )
                    # Record PDF report activity
                    activity = "Reports: PDF report generated successfully"
                    save_activity(activity)
                    # Save PDF report execution history
                    save_task(
                        task_name="PDF Report",
                        user_instruction="Generate attendance PDF report",
                        status="Success",
                        result=json.dumps(pdf_result, default=str)
                    )

                except Exception as e:

                    # Save failed PDF report execution
                    save_task(
                        task_name="PDF Report",
                        user_instruction="Generate attendance PDF report",
                        status="Failed",
                        result=str(e)
                    )

                    st.error(f"PDF generation failed: {e}")

    # PDF download
    pdf_result = st.session_state.get("pdf_report_result")

    if pdf_result:

        pdf_path = pdf_result.get("file_path")

        if pdf_path and Path(pdf_path).exists():

            with open(pdf_path, "rb") as pdf_file:

                st.download_button(
                    "Download Attendance PDF",
                    data=pdf_file.read(),
                    file_name="attendance_report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
 # EXECUTION HISTORY PAGE
elif page == "Execution History":

    page_header(
        "Workflow Execution History",
        "Monitor workflow executions, review performance, "
        "and track previous task results."
    )

    st.divider()

    # Retrieve workflow history
    tasks = get_all_tasks()

    if tasks:

        # Execution History Dashboard Metrics
        total_executions = len(tasks)

        successful_executions = sum(
            1 for task in tasks
            if task["status"] == "Success"
        )

        failed_executions = sum(
            1 for task in tasks
            if task["status"] == "Failed"
        )

        st.subheader("Execution Overview")

        st.caption(
            "A summary of all recorded workflow executions "
            "and their completion status."
        )

        metric1, metric2, metric3 = st.columns(3)

        with metric1:
            st.metric(
                "Total Executions",
                total_executions
            )

        with metric2:
            st.metric(
                "Successful",
                successful_executions
            )

        with metric3:
            st.metric(
                "Failed",
                failed_executions
            )

        st.divider()

        # EXECUTION HISTORY VISUAL ANALYTICS
        st.subheader("Execution History Analytics")

        st.caption(
            "Visual insights into workflow success, failures, "
            "and execution distribution."
        )

        chart_col1, chart_col2 = st.columns(2)

        # Success vs Failed Chart
        with chart_col1:

            st.write("**Success vs Failed Executions**")

            status_data = pd.DataFrame({
                "Status": ["Success", "Failed"],
                "Count": [
                    successful_executions,
                    failed_executions
                ]
            })

            st.bar_chart(
                status_data.set_index("Status")
            )

        # Workflow-wise Execution Chart
        with chart_col2:

            st.write("**Workflow-wise Executions**")

            workflow_counts = {}

            for task in tasks:

                task_name = task["task_name"]

                workflow_counts[task_name] = (
                    workflow_counts.get(task_name, 0) + 1
                )

            workflow_data = pd.DataFrame({
                "Workflow": list(workflow_counts.keys()),
                "Executions": list(workflow_counts.values())
            })

            st.bar_chart(
                workflow_data.set_index("Workflow")
            )

        st.divider()

        st.subheader("Filter Executions")

        st.caption(
            "Narrow down execution records by workflow type, "
            "execution status, or Task ID."
        )

        col1, col2, col3 = st.columns(3)

        # Workflow type filter
        with col1:

            task_names = ["All"] + sorted(
                list(set(task["task_name"] for task in tasks))
            )

            selected_name = st.selectbox(
                "Workflow Type",
                task_names
            )

        # Status filter
        with col2:

            statuses = ["All", "Success", "Failed"]

            selected_status = st.selectbox(
                "Execution Status",
                statuses
            )

        # Task ID search
        with col3:

            search_task_id = st.text_input(
                "Search Task ID",
                placeholder="Enter Task ID"
            )

        # Apply filters
        filtered_tasks = tasks

        if selected_name != "All":

            filtered_tasks = [
                task for task in filtered_tasks
                if task["task_name"] == selected_name
            ]

        if selected_status != "All":

            filtered_tasks = [
                task for task in filtered_tasks
                if task["status"] == selected_status
            ]

        if search_task_id.strip():

            filtered_tasks = [
                task for task in filtered_tasks
                if str(task["task_id"]) == search_task_id.strip()
            ]

        # Export workflow execution history
        st.subheader("Export Execution History")

        st.caption(
            "Download the filtered workflow execution records "
            "as a CSV file."
        )

        if filtered_tasks:

            export_data = []

            for task in filtered_tasks:

                export_data.append({
                    "Task ID": task["task_id"],
                    "Task Name": task["task_name"],
                    "Status": task["status"],
                    "Created At": task["created_at"],
                    "User Instruction": task["user_instruction"],
                    "Execution Result": task["result"]
                })

            export_df = pd.DataFrame(export_data)

            csv_data = export_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="Export History as CSV",
                data=csv_data,
                file_name="smartflow_execution_history.csv",
                mime="text/csv",
                use_container_width=True
            )

        else:

            st.info("No records available to export.")

        if filtered_tasks:

            # Display filtered execution history table
            st.subheader("Execution Records")

            st.caption(
                "A list of workflow executions matching "
                "your selected filters."
            )

            history_data = []

            for task in filtered_tasks:

                history_data.append({
                    "Task ID": task["task_id"],
                    "Task Name": task["task_name"],
                    "Status": task["status"],
                    "Created At": task["created_at"]
                })

            st.dataframe(
                history_data,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No workflow executions match the selected filters.")

        st.divider()

        # Select workflow execution
        st.subheader("View Execution Details")

        st.caption(
            "Select a Task ID to inspect its execution "
            "information and results."
        )

        if filtered_tasks:

            task_ids = [
                task["task_id"]
                for task in filtered_tasks
            ]

            selected_task_id = st.selectbox(
                "Select Task ID",
                task_ids
            )

            # Retrieve selected task
            selected_task = get_task_by_id(
                selected_task_id
            )

            if selected_task:

                st.markdown(
                    f"### Task: {selected_task['task_name']}"
                )

                st.write("**Task ID:**", selected_task["task_id"])
                st.write("**Status:**", selected_task["status"])
                st.write("**Created At:**", selected_task["created_at"])

                st.write("**User Instruction:**")
                st.write(selected_task["user_instruction"])

                st.write("**Execution Result:**")

               
        st.divider()

        # WORKFLOW EXECUTION TIMELINE
        st.subheader("Workflow Execution Timeline")

        st.caption(
            "A chronological view of the 10 most recent "
            "workflow executions."
        )

        timeline_tasks = sorted(
            tasks,
            key=lambda task: task["task_id"],
            reverse=True
        )

        for task in timeline_tasks[:10]:

            with st.container(border=True):

                col1, col2 = st.columns([3, 1])

                with col1:

                    st.markdown(
                        f"**{task['task_name']}**"
                    )

                    st.caption(
                        f"Task ID: {task['task_id']}"
                    )

                    st.caption(
                        f"Executed At: {task['created_at']}"
                    )

                with col2:

                    if task["status"] == "Success":

                        st.success("Success")

                    else:

                        st.error("Failed")

            

        
        st.divider()

       

    else:

        st.info(
            "No workflow execution history available yet."
        )  