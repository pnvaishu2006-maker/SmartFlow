from backend.backend_service import process_analysis

# Sample analysis results
analysis_result = {

    "task_name": "Attendance Analysis",

    "total_employees": 50,

    "below_75": 3,

    "status": "Success",

    "employees": [

        {
            "name": "Employee A",
            "attendance": 62
        },

        {
            "name": "Employee B",
            "attendance": 68
        },

        {
            "name": "Employee C",
            "attendance": 71
        }

    ]

}

# Execute backend workflow
result = process_analysis(
    analysis_result,
    "Find employees with attendance below 75%"
)

print("\nBACKEND EXECUTION RESULT")

print("Task ID:", result["task_id"])
print("Status:", result["status"])

if result["status"] == "Success":
    print("Report:", result["report_path"])
else:
    print("Error:", result["error"])
from backend.database import get_task_by_id

task = get_task_by_id(4)

print("\nSAVED DATABASE RECORD")
print("Task Name:", task["task_name"])
print("Status:", task["status"])
print("Result:", task["result"])