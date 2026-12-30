from agent import execute_workflow

plan = {
    "workflow": "data_analysis",
    "tasks": [
        {
            "task_id": 1,
            "tool": "analyze_file",
            "depends_on": [99]
        }
    ]
}

context = {
    "file_path": "test_attendance.csv",
    "question": "Analyze attendance."
}

result = execute_workflow(plan, context)

print("\nSMARTFLOW INVALID DEPENDENCY TEST")
print("=================================")

print("Success:", result["success"])
print("Error:", result["error"])

print("Executed Tasks:", result["results"])