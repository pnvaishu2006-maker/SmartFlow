from backend.database import (
    create_database,
    save_task,
    get_all_tasks,
    get_task_by_id,
    update_task_status,
    save_task_result,
    save_activity,
    get_recent_activities
)

# Initialize database
create_database()

# Save a new task
task_id = save_task(
    "Attendance Analysis",
    "Find employees below 75%",
    "Running",
    "Analysis in progress"
)

print("\nTask created!")
print("Task ID:", task_id)

# Update task status
update_task_status(task_id, "Success")

# Update task result
save_task_result(
    task_id,
    "8 employees identified below 75%"
)

print("\nTask updated successfully!")

# Retrieve individual task
print("\nTASK DETAILS")

task = get_task_by_id(task_id)
print(task)

# Retrieve all tasks
print("\nALL TASK HISTORY")

tasks = get_all_tasks()

for task in tasks:
    print(task)

# Test activity history

print("\nACTIVITY HISTORY TEST")

activity_id = save_activity(
    "Database activity storage test"
)

print("Activity saved! ID:", activity_id)

activities = get_recent_activities()

print("\nRECENT ACTIVITIES")

for activity in activities:
    print(activity)

print("\nActivity history test completed!")