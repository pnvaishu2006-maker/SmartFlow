from agent import execute_workflow

plan = {
    "workflow": "data_analysis",
    "tasks": [
        {
            "task_id": 1,
            "tool": "analyze_file",
            "depends_on": []
        },
        {
            "task_id": 2,
            "tool": "generate_pdf_report",
            "depends_on": [1]
        }
    ]
}

# Intentionally provide a nonexistent file
context = {
    "file_path": "missing_file.csv",
    "question": "Analyze attendance."
}

result = execute_workflow(plan, context)

print("\nSMARTFLOW DEPENDENCY FAILURE TEST")
print("=================================")

print("Success:", result["success"])
print("Error:", result["error"])

print("\nExecuted Tasks:")

for task in result["results"]:
    print("Task:", task["task_id"])
    print("Tool:", task["tool"])

print("\nDependency failure test completed.")