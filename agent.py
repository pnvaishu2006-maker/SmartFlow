from backend.report_generator import generate_pdf_report as create_pdf_report
import json
import re
from pathlib import Path
import pandas as pd
from modules.email_agent import (
    read_emails as gmail_read_emails,
    summarize_email as gmail_summarize_email,
    generate_email_reply as gmail_generate_email_reply
)

from config import get_gemini_response
from modules.data_analyzer import analyze_attendance

BASE_DIR = Path(__file__).resolve().parent


def understand_instruction(user_instruction):

    if not user_instruction or not user_instruction.strip():
        raise ValueError("Instruction cannot be empty.")

    prompt = f"""
    You are the instruction understanding module
    of SmartFlow, an AI workflow automation agent.

    Identify which category matches the user's instruction.

    Available categories:

    email_assistant
    data_analysis
    generate_report
    general_chat

    User instruction:
    {user_instruction}

    Return ONLY one category name.
    Do not explain your answer.
    """

    try:
        response = get_gemini_response(prompt)
        workflow = response.strip().lower()

    except Exception:
        instruction = user_instruction.lower()
        if any(word in instruction for word in [
            "email", "emails", "reply", "summarize email",
            "inbox", "mail"
        ]):
            workflow = "email_assistant"
        elif any(word in instruction for word in [
            "report", "pdf"
        ]):
            workflow = "generate_report"
        elif any(word in instruction for word in [
            "data", "csv", "excel", "attendance",
            "analyze", "analysis"
        ]):
            workflow = "data_analysis"
        else:
            workflow = "general_chat"
    

    allowed_workflows = [
        "email_assistant",
        "data_analysis",
        "generate_report",
        "general_chat"
    ]

    if workflow not in allowed_workflows:
        workflow = "general_chat"

    return {
        "user_instruction": user_instruction,
        "workflow": workflow
    }

def create_task_plan(user_instruction, workflow=None):

    if workflow is None:
        understanding = understand_instruction(user_instruction)
        workflow = understanding["workflow"]

    # Step 2: Define approved tools
    allowed_tools = [
        "read_emails",
        "summarize_email",
        "generate_email_reply",
        "analyze_file",
        "generate_pdf_report"
    ]

    # Step 3: Ask Gemini to create a task plan
    prompt = f"""
    You are the workflow planner for SmartFlow.

    User instruction: {user_instruction}

    Detected workflow: {workflow}

    Approved tools:
    {allowed_tools}

    Create a task plan using only the approved tools.

    Rules:
    1. Divide the instruction into small tasks.
    2. Arrange tasks in execution order.
    3. Use multiple tasks when necessary.
    4. Do not invent tool names.
    5. Do not send emails.
    6. If the workflow is general_chat, return an empty tasks list.
    7. Every task must have a unique integer task_id.
    8. Every task must include a depends_on field.
    9. Use an empty list [] if a task has no dependencies.
    10. Use previous task IDs in depends_on when a task needs their output.
    11. Do not create dependencies on tasks that do not exist.

       Return ONLY valid JSON in this format:

    {{
        "workflow": "email_assistant",
        "tasks": [
            {{
                "task_id": 1,
                "tool": "read_emails",
                "description": "Read emails",
                "depends_on": []
            }},
            {{
                "task_id": 2,
                "tool": "summarize_email",
                "description": "Summarize emails",
                "depends_on": [1]
            }}
        ]
    }}
    """

    try:
        response = get_gemini_response(prompt)
        plan = json.loads(response.strip())

    except Exception:
        if workflow == "email_assistant":
            plan = {
                "workflow": "email_assistant",
                "tasks": [
                    {
                        "task_id": 1,
                        "tool": "read_emails",
                        "description": "Read emails",
                        "depends_on": []
                    },
                    {
                        "task_id": 2,
                        "tool": "summarize_email",
                        "description": "Summarize the first email",
                        "depends_on": [1]
                    },
                    {
                        "task_id": 3,
                        "tool": "generate_email_reply",
                        "description": "Generate a reply for the first email",
                        "depends_on": [1]
                    }
                ]
            }
        elif workflow == "data_analysis":
            plan = {
                "workflow": "data_analysis",
                "tasks": [
                    {
                        "task_id": 1,
                        "tool": "analyze_file",
                        "description": "Analyze uploaded dataset",
                        "depends_on": []
                    }
                ]
            }
        elif workflow == "generate_report":
            plan = {
                "workflow": "generate_report",
                "tasks": [
                    {
                        "task_id": 1,
                        "tool": "analyze_file",
                        "description": "Analyze dataset",
                        "depends_on": []
                    },
                    {
                        "task_id": 2,
                        "tool": "generate_pdf_report",
                        "description": "Generate PDF report",
                        "depends_on": [1]
                    }
                ]
            }
        else:
            raise ValueError(
                "No offline workflow available for this instruction."
            )



    # Step 5: Validate the plan
    if plan.get("workflow") != workflow:
        raise ValueError("Workflow mismatch.")

    tasks = plan.get("tasks")

    if not isinstance(tasks, list):
        raise ValueError("Tasks must be a list.")

    task_ids = set()

    for task in tasks:

        if not isinstance(task, dict):
            raise ValueError("Invalid task format.")

        if task.get("tool") not in allowed_tools:
            raise ValueError("Unapproved tool detected.")

        task_id = task.get("task_id")

        if not isinstance(task_id, int) or isinstance(task_id, bool):
            raise ValueError("Invalid task ID.")

        if task_id in task_ids:
            raise ValueError("Duplicate task ID.")

        task_ids.add(task_id)

        dependencies = task.get("depends_on")

        if not isinstance(dependencies, list):
            raise ValueError("Dependencies must be a list.")

    for task in tasks:

        for dependency in task["depends_on"]:

            if dependency not in task_ids:
                raise ValueError("Unknown task dependency.")

            if dependency >= task["task_id"]:
                raise ValueError("Invalid task dependency order.")

            if dependency not in {
                previous["task_id"]
                for previous in tasks
                if previous["task_id"] < task["task_id"]
            }:
                raise ValueError("Dependency must refer to an earlier task.")

    return plan

# STEP 11: Mock tool functions

def read_emails():
    return gmail_read_emails()


def summarize_email(email):
    return gmail_summarize_email(email)


def generate_email_reply(email):
    return gmail_generate_email_reply(email)


def analyze_file(file_path, question):

    # Step 1: Resolve the file path
    path = Path(file_path)

    if not path.is_absolute():
        path = BASE_DIR / path

    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}"
        )

    # Step 2: Load the dataset
    if path.suffix.lower() == ".csv":
        df = pd.read_csv(path)

    elif path.suffix.lower() in [".xlsx", ".xls"]:
        df = pd.read_excel(path)

    else:
        raise ValueError("Unsupported file format.")

    # Step 3: Identify the attendance condition
    question = question.lower()

    match = re.search(
        r"(<=|>=|<|>)\s*(\d+(?:\.\d+)?)\s*%?",
        question
    )

    if match:
        operator = match.group(1)
        value = float(match.group(2))

    else:
        match = re.search(
            r"(less than|below|under|greater than|more than|above|over)"
            r"\s*(\d+(?:\.\d+)?)\s*%?",
            question
        )

        if not match:
            raise ValueError(
                "Please specify an attendance condition, "
                "such as below 75% or above 80%."
            )

        word = match.group(1)

        operator = (
            "<" if word in ["less than", "below", "under"]
            else ">"
        )

        value = float(match.group(2))

    # Step 4: Validate percentage
    if not 0 <= value <= 100:
        raise ValueError("Attendance must be between 0 and 100.")

    # Step 5: Call Member 3's actual function
    analysis = analyze_attendance(
        df,
        value,
        operator
    )

    # Step 6: Return results
    return {
        "file": path.name,
        "condition": f"Attendance {operator} {value}%",
        "analysis": analysis
    }


def generate_pdf_report(report_data):

    # Get actual analysis results
    analysis = report_data.get("analysis", {})

    filtered_employees = analysis.get(
        "filtered_employees", []
    )

    ranking = analysis.get("ranking", [])

    # Convert Member 3 output into Member 5 format
    employee_details = []

    for employee in filtered_employees:
        employee_details.append({
            "name": employee["Employee"],
            "attendance": round(employee["Attendance"], 2)
        })

    pdf_data = {
        "task_name": "Employee Attendance Analysis Report",
        "total_employees": len(ranking),
        "below_75": len(filtered_employees),
        "status": "Completed",
        "employees": employee_details
    }

    # Generate actual PDF
    pdf_path = create_pdf_report(pdf_data)

    return {
        "message": "PDF report generated successfully!",
        "file_path": pdf_path
    }


# STEP 12: Tool Registry

def register_tools():

    tools = {
        "read_emails": read_emails,
        "summarize_email": summarize_email,
        "generate_email_reply": generate_email_reply,
        "analyze_file": analyze_file,
        "generate_pdf_report": generate_pdf_report
    }

    return tools

# STEP 13: Workflow Executor

def execute_workflow(plan, context=None):

    if context is None:
        context = {}
    # Validate task format before execution
    tasks = plan.get("tasks", [])

    if not isinstance(tasks, list):
        return {
            "success": False,
            "error": "Tasks must be a list.",
            "results": []
        }

            # Validate dependencies
    for task in tasks:
        dependencies = task.get("depends_on")

        if not isinstance(dependencies, list):
            return {
                "success": False,
                "error": "Invalid dependencies.",
                "results": []
            }

            # Validate tool names
    for task in tasks:
        tool_name = task.get("tool")

        if not isinstance(tool_name, str) or not tool_name.strip():
            return {
                "success": False,
                "error": "Invalid or missing tool name.",
                "results": []
            }

    if not all(isinstance(task, dict) for task in tasks):
        return {
            "success": False,
            "error": "Invalid task format.",
            "results": []
        }

    # Validate task IDs
    task_ids = [task.get("task_id") for task in tasks]

    for task_id in task_ids:
        if (
            not isinstance(task_id, int)
            or isinstance(task_id, bool)
            or task_id <= 0
        ):
            return {
                "success": False,
                "error": "Invalid task ID.",
                "results": []
            }

    # Validate duplicate task IDs
    if len(task_ids) != len(set(task_ids)):
        return {
            "success": False,
            "error": "Duplicate task ID detected.",
            "results": []
        }

    # Validate all dependency IDs and their order
    for task in tasks:
        for dependency in task["depends_on"]:

            if dependency not in task_ids:
                return {
                    "success": False,
                    "error": "Unknown task dependency.",
                    "results": []
                }

            if dependency >= task["task_id"]:
                return {
                    "success": False,
                    "error": "Invalid task dependency order.",
                    "results": []
                }

    if len(task_ids) != len(set(task_ids)):
        return {
            "success": False,
            "error": "Duplicate task ID detected.",
            "results": []
        }

    tools = register_tools()

    results = []
    task_outputs = {}

    for task in plan["tasks"]:





        dependencies = task.get("depends_on", [])

        if not all(dependency in task_outputs for dependency in dependencies):
            return {
                "success": False,
                "error": "A required task dependency is missing.",
                "results": results
            }

        dependency_outputs = [
            task_outputs[dependency]
            for dependency in dependencies
        ]

        input_data = dependency_outputs[-1] if dependency_outputs else None
        tool_name = task["tool"]

        # Check whether the tool is approved
        if tool_name not in tools:
            return {
                "success": False,
                "error": f"Tool not approved: {tool_name}",
                "results": results
            }

        tool_function = tools[tool_name]

        try:

            if tool_name == "read_emails":

                output = tool_function()

            elif tool_name == "summarize_email":

                email = input_data

                if isinstance(email, list):
                    if not email:
                        raise ValueError("No emails available to summarize.")
                    email = email[0]

                if email is None:
                    email = context.get("email")

                if not isinstance(email, dict):
                    raise ValueError("Invalid email data for summarization.")

                output = tool_function(email)

            elif tool_name == "generate_email_reply":

                email = input_data

                if isinstance(email, list):
                    if not email:
                        raise ValueError("No emails available for reply generation.")
                    email = email[0]

                if email is None:
                    email = context.get("email")

                if not isinstance(email, dict):
                    raise ValueError("Invalid email data for reply generation.")

                output = tool_function(email)

            elif tool_name == "analyze_file":

                if "file_path" not in context:
                    raise ValueError("File path is missing.")

                file_path = context["file_path"]
                question = context.get("question", "")

                if input_data is not None:
                    question = input_data

                output = tool_function(file_path, question)

            elif tool_name == "generate_pdf_report":

                report_data = input_data

                if report_data is None:
                    report_data = context.get("report_data")

                if report_data is None:
                    raise ValueError("Report data is missing.")

                output = tool_function(report_data)

            else:

                raise ValueError(f"Unsupported tool: {tool_name}")

            # Save task result
            results.append({
                "task_id": task["task_id"],
                "tool": tool_name,
                "output": output
            })

            task_outputs[task["task_id"]] = output

        except Exception as error:

            return {
                "success": False,
                "workflow": plan["workflow"],
                "error": str(error),
                "results": results
            }

    return {
        "success": True,
        "workflow": plan["workflow"],
        "results": results,
        "error": None
    }



# STEP 14: Main AI Agent Function

def get_agent_response(user_instruction, context=None):

    try:

        # Step 1: Understand user instruction
        understanding = understand_instruction(user_instruction)

        workflow = understanding["workflow"]

        # Step 2: Handle general conversation
        if workflow == "general_chat":

            response = get_gemini_response(user_instruction)

            return {
                "success": True,
                "workflow": workflow,
                "message": response,
                "result": None,
                "error": None
            }

        # Step 3: Create task plan
        plan = create_task_plan(user_instruction, workflow)

        # Step 4: Execute workflow
        execution_result = execute_workflow(plan, context)

        # Step 5: Return final result
        return {
            "success": execution_result["success"],
            "workflow": workflow,
            "message": "Workflow completed successfully"
                       if execution_result["success"]
                       else "Workflow execution failed",
            "result": execution_result["results"],
            "error": execution_result["error"]
        }

    except Exception as error:

        return {
            "success": False,
            "workflow": None,
            "message": "Unable to complete the request",
            "result": None,
            "error": str(error)
        }
