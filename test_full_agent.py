
from agent import get_agent_response

# User instruction
instruction = "Read my emails and summarize them."

# Input context
context = {
    "email": "The project meeting is scheduled for Monday at 10 AM."
}

# Get AI Agent response
result = get_agent_response(instruction, context)

# Display the result
print("\nSMARTFLOW AI AGENT")
print("==================")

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
