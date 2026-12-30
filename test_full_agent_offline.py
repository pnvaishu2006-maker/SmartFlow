
from unittest.mock import patch
import agent

instruction = "Read my emails and summarize them."

mock_plan = """
{
    "workflow": "email_assistant",
    "tasks": [
        {
            "task_id": 1,
            "tool": "read_emails",
            "description": "Read emails",
            "depends_on": []
        },
        {
            "task_id": 2,
            "tool": "summarize_email",
            "description": "Summarize emails",
            "depends_on": [1]
        }
    ]
}
"""

try:
    with patch.object(
        agent,
        "understand_instruction",
        return_value={
            "user_instruction": instruction,
            "workflow": "email_assistant"
        }
    ), patch.object(
        agent,
        "get_gemini_response",
        return_value=mock_plan
    ):

        result = agent.get_agent_response(instruction)

    print("\nSMARTFLOW FULL AGENT OFFLINE TEST")
    print("================================")

    print("Success:", result["success"])
    print("Workflow:", result["workflow"])
    print("Message:", result["message"])

    print("\nExecution Results:")

    if result["result"]:
        for task in result["result"]:
            print("\nTask:", task["task_id"])
            print("Tool:", task["tool"])
            print("Output:", task["output"])

    print("\nError:", result["error"])

except Exception as error:
    print("Error:", error)
