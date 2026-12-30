import sqlite3

connection = sqlite3.connect("database/workflow.db")

cursor = connection.cursor()

# CREATE TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS task_history (
    task_id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_name TEXT NOT NULL,
    user_instruction TEXT,
    status TEXT,
    result TEXT,
    created_at TEXT
)
""")

# INSERT DATA
cursor.execute("""
INSERT INTO task_history
(task_name, user_instruction, status, result, created_at)
VALUES (?, ?, ?, ?, ?)
""", (
    "Attendance Analysis",
    "Find employees with attendance below 75%",
    "Success",
    "8 employees identified below 75%",
    "2026-12-19 17:00:00"
))

connection.commit()

# SELECT DATA
cursor.execute("SELECT * FROM task_history")

tasks = cursor.fetchall()

print("\nTASK HISTORY")

for task in tasks:
    print(task)

connection.close()