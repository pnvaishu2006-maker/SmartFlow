
from agent import execute_workflow

# Multi-step sample plan
sample_plan = {
    "workflow": "email_assistant",

    "tasks": [
        {
            "task_id": 1,
            "tool": "read_emails",
            "description": "Read emails"
        },
        {
            "task_id": 2,
            "tool": "summarize_email",
            "description": "Summarize emails"
        }
    ]
}

# Input context
context = {
    "email": "Meeting scheduled for Monday at 10 AM."
}

# Execute workflow
result = execute_workflow(sample_plan, context)

print("\nSMARTFLOW MULTI-STEP RESULT")
print("---------------------------")

print("Success:", result["success"])

for task in result["results"]:
    print("\nTask:", task["task_id"])
    print("Tool:", task["tool"])
    print("Output:", task["output"])

print("\nError:", result["error"])
