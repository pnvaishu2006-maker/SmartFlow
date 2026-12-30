
from unittest.mock import patch
import agent

instruction = "Read my emails, summarize them and generate replies."

with patch.object(
    agent,
    "get_gemini_response",
    side_effect=RuntimeError("503 UNAVAILABLE")
):

    understanding = agent.understand_instruction(instruction)

    print("Detected workflow:", understanding["workflow"])

    plan = agent.create_task_plan(
        instruction,
        understanding["workflow"]
    )

    print("\nOffline task plan:")

    for task in plan["tasks"]:
        print(
            "Task:", task["task_id"],
            "| Tool:", task["tool"]
        )

print("\nOffline planning test completed!")
