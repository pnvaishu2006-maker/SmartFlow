from agent import execute_workflow

plan = {
    "workflow": "data_analysis",
    "tasks": [
        {
            "task_id": 1,
            "tool": "analyze_file"
        }
    ]
}

context = {
    "file_path": "test_attendance.csv",
    "question": "Find employees with attendance below 75%."
}

result = execute_workflow(plan, context)

print("\nSMARTFLOW MISSING DEPENDENCIES TEST")
print("====================================")
print("Success:", result["success"])
print("Error:", result["error"])
print("Executed Tasks:", result["results"])