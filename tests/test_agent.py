
from agent import understand_instruction

instructions = [
    "Analyze my sales Excel file and find the total revenue.",
    "Create a PDF report for my project.",
    "What can SmartFlow do?"
]

for instruction in instructions:

    print("\nTesting:", instruction)

    try:
        result = understand_instruction(instruction)

        print("Detected Workflow:", result["workflow"])

    except Exception as error:
        print("Request failed:", error)

    print("-" * 50)
