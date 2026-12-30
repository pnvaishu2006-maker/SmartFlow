from agent import execute_workflow

plan = {
    "workflow": "data_analysis",
    "tasks": [
        {
            "task_id": 1,
            "tool": "delete_database",
            "depends_on": []
        }
    ]
}

context = {}

result = execute_workflow(plan, context)

print("\nSMARTFLOW UNAPPROVED TOOL TEST")
print("==============================")

print("Success:", result["success"])
print("Error:", result["error"])
print("Executed Tasks:", result["results"])