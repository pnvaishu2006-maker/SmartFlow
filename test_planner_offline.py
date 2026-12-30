
from unittest.mock import patch
import agent

instruction = "Analyze my sales Excel file."

mock_response = """
{
    "workflow": "data_analysis",
    "tasks": [
        {
            "task_id": 1,
            "tool": "analyze_file",
            "description": "Analyze the sales Excel file.",
            "depends_on": []
        }
    ]
}
"""

try:
    with patch("agent.get_gemini_response", return_value=mock_response):
       plan = agent.create_task_plan(
    instruction,
    workflow="data_analysis"
)

    print("\nSMARTFLOW OFFLINE PLANNER TEST")
    print("------------------------------")

    print("Workflow:", plan["workflow"])

    for task in plan["tasks"]:
        print("\nTask ID:", task["task_id"])
        print("Tool:", task["tool"])
        print("Description:", task["description"])
        print("Depends on:", task["depends_on"])

    print("\nPlanner validation successful!")

except Exception as error:
    print("Error:", error)
