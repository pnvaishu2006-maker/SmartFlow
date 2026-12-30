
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

context = {
    "file_path": "test_attendance.csv",
    "question": "Find employees with attendance below 75%."
}

result = execute_workflow(plan, context)

print("\nSMARTFLOW ANALYSIS-TO-REPORT TEST")
print("================================")

print("Success:", result["success"])

for task in result["results"]:
    print("\nTask ID:", task["task_id"])
    print("Tool:", task["tool"])
    print("Output:", task["output"])

print("\nError:", result["error"])
