
import json
from unittest.mock import patch
import agent
from modules.email_agent import analyze_email_cached

instruction = "Read my emails, summarize them and generate replies."

# Clear cached email analysis
analyze_email_cached.cache_clear()

# Offline workflow plan
mock_plan = {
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
            "description": "Summarize the first email",
            "depends_on": [1]
        },
        {
            "task_id": 3,
            "tool": "generate_email_reply",
            "description": "Generate a reply",
            "depends_on": [1]
        }
    ]
}

sample_emails = [
    {
        "id": "test_001",
        "sender": "customer@example.com",
        "subject": "Product Complaint",
        "body": "I received a damaged product. Please arrange a replacement.",
        "source": "sample"
    }
]

def mock_understand_instruction(user_instruction):
    return {
        "user_instruction": user_instruction,
        "workflow": "email_assistant"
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
        with patch.object(
            agent,
            "read_emails",
            return_value=sample_emails
        ):
            with patch(
                "modules.email_agent.generate_ai_response",
                side_effect=[
                    json.dumps({
                        "summary": "Customer received a damaged product.",
                        "category": "Complaint"
                    }),
                    "We are sorry to hear about the damaged product. Our team will review your concern."
                ]
            ):
                result = agent.get_agent_response(instruction)

print("\nSMARTFLOW COMPLETE EMAIL WORKFLOW")
print("=================================")

print("Success:", result["success"])
print("Workflow:", result["workflow"])
print("Message:", result.get("message"))

for task in result.get("result", []):
    print("\nTask ID:", task["task_id"])
    print("Tool:", task["tool"])
    print("Output:", task["output"])

print("\nNo real emails were sent.")
