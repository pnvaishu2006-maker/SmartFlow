
import json
from unittest.mock import patch
import agent

instruction = "Find employees with attendance below 75%"

context = {
    "file_path": "data/attendance.csv",
    "question": "Find employees with attendance below 75%"
}

# Mock workflow classification
def mock_understand_instruction(user_instruction):
    return {
        "user_instruction": user_instruction,
        "workflow": "data_analysis"
    }

# Mock AI task planner response
mock_plan = {
    "workflow": "data_analysis",
    "tasks": [
        {
            "task_id": 1,
            "tool": "analyze_file",
            "description": "Analyze attendance below 75%",
            "depends_on": []
        }
    ]
}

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

print("\nSMARTFLOW FULL DATA ANALYSIS TEST")
print("=================================")
print("Success:", result["success"])
print("Workflow:", result["workflow"])
print("Message:", result.get("message"))

if result["success"]:
    for task in result["result"]:
        print("\nTask ID:", task["task_id"])
        print("Tool:", task["tool"])
        print("Output:", task["output"])

else:
    print("Error:", result.get("error"))
