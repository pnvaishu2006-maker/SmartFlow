
from agent import create_task_plan

instruction = "Analyze my sales Excel file."

try:
    plan = create_task_plan(instruction)

    print("\nSMARTFLOW TASK PLAN")
    print("-------------------")

    print("Workflow:", plan["workflow"])

    for task in plan["tasks"]:
        print("\nTask ID:", task["task_id"])
        print("Tool:", task["tool"])
        print("Description:", task["description"])
        print("Depends on:", task["depends_on"])

except Exception as error:
    print("Error:", error)
