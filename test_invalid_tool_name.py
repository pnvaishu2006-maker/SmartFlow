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

context = {
    "file_path": "test_attendance.csv",
    "question": "Find employees with attendance below 75%."
}

result = execute_workflow(plan, context)

print("\nSMARTFLOW INVALID TOOL NAME TEST")
print("==================================")
print("Success:", result["success"])
print("Error:", result["error"])
print("Executed Tasks:", result["results"])