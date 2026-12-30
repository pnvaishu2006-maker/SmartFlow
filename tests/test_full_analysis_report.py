
import json
from pathlib import Path
from unittest.mock import patch
import agent

instruction = (
    "Analyze attendance.csv and generate a PDF report "
    "for employees below 75% attendance"
)

context = {
    "file_path": "data/attendance.csv",
    "question": "Find employees with attendance below 75%"
}

# Mock the workflow classification
def mock_understand_instruction(user_instruction):
    return {
        "user_instruction": user_instruction,
        "workflow": "data_analysis"
    }

# Two-task workflow plan
mock_plan = {
    "workflow": "data_analysis",
    "tasks": [
        {
            "task_id": 1,
            "tool": "analyze_file",
            "description": "Analyze attendance data",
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

# Execute complete workflow offline
with patch.object(
    agent,
    "understand_instruction",
    side_effect=mock_understand_instruction
):
    with patch.object(
        agent,
        "get_gemini_response",
        return_value=json.dumps(mock_plan)
    ):
        result = agent.get_agent_response(
            instruction,
            context
        )

print("\nSMARTFLOW COMPLETE REPORT WORKFLOW")
print("==================================")

print("Success:", result["success"])
print("Workflow:", result["workflow"])
print("Message:", result.get("message"))

if result["success"]:

    for task in result["result"]:
        print("\nTask ID:", task["task_id"])
        print("Tool:", task["tool"])
        print("Output:", task["output"])

    pdf_path = Path(
        result["result"][1]["output"]["file_path"]
    )

    print("\nPDF Exists:", pdf_path.exists())

else:
    print("Error:", result.get("error"))
