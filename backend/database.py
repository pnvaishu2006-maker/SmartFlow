import sqlite3
from pathlib import Path
from datetime import datetime

# Find project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database location
DB_PATH = BASE_DIR / "database" / "workflow.db"


# 1. CREATE DATABASE
def create_database():

    connection = None

    try:
        DB_PATH.parent.mkdir(parents=True, exist_ok=True)

        connection = sqlite3.connect(DB_PATH)

        cursor = connection.cursor()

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
        # Create activity history table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS activity_history (

            activity_id INTEGER PRIMARY KEY AUTOINCREMENT,
            activity TEXT NOT NULL,
            created_at TEXT NOT NULL

        )
        """)
        connection.commit()

        print("Database initialized successfully!")

    except sqlite3.Error as e:
        print("Database creation error:", e)
        raise

    finally:
        if connection:
            connection.close()


# 2. SAVE TASK
def save_task(task_name, user_instruction, status, result):

    connection = None

    try:
        connection = sqlite3.connect(DB_PATH)

        cursor = connection.cursor()

        created_at = datetime.now().isoformat(timespec="seconds")

        cursor.execute("""
        INSERT INTO task_history
        (task_name, user_instruction, status, result, created_at)
        VALUES (?, ?, ?, ?, ?)
        """, (
            task_name,
            user_instruction,
            status,
            result,
            created_at
        ))

        connection.commit()

        task_id = cursor.lastrowid

        return task_id

    except sqlite3.Error as e:
        print("Error saving task:", e)
        raise

    finally:
        if connection:
            connection.close()


# 3. GET ALL TASKS
def get_all_tasks():

    connection = None

    try:
        connection = sqlite3.connect(DB_PATH)

        connection.row_factory = sqlite3.Row

        cursor = connection.cursor()

        cursor.execute("""
        SELECT * FROM task_history
        ORDER BY task_id DESC
        """)

        tasks = [dict(row) for row in cursor.fetchall()]

        return tasks

    except sqlite3.Error as e:
        print("Error retrieving tasks:", e)
        raise

    finally:
        if connection:
            connection.close()


# 4. GET TASK BY ID
def get_task_by_id(task_id):

    connection = None

    try:
        connection = sqlite3.connect(DB_PATH)

        connection.row_factory = sqlite3.Row

        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM task_history WHERE task_id = ?",
            (task_id,)
        )

        task = cursor.fetchone()

        return dict(task) if task else None

    except sqlite3.Error as e:
        print("Error retrieving task:", e)
        raise

    finally:
        if connection:
            connection.close()


# 5. UPDATE TASK STATUS
def update_task_status(task_id, status):

    connection = None

    try:
        connection = sqlite3.connect(DB_PATH)

        cursor = connection.cursor()

        cursor.execute("""
        UPDATE task_history
        SET status = ?
        WHERE task_id = ?
        """, (status, task_id))

        connection.commit()

        return cursor.rowcount > 0

    except sqlite3.Error as e:
        print("Error updating task status:", e)
        raise

    finally:
        if connection:
            connection.close()


# 6. SAVE TASK RESULT
def save_task_result(task_id, result):

    connection = None

    try:
        connection = sqlite3.connect(DB_PATH)

        cursor = connection.cursor()

        cursor.execute("""
        UPDATE task_history
        SET result = ?
        WHERE task_id = ?
        """, (result, task_id))

        connection.commit()

        return cursor.rowcount > 0

    except sqlite3.Error as e:
        print("Error saving task result:", e)
        raise

    finally:
        if connection:
            connection.close()

# 7. SAVE ACTIVITY
def save_activity(activity):

    connection = None

    try:
        connection = sqlite3.connect(DB_PATH)

        cursor = connection.cursor()

        created_at = datetime.now().isoformat(timespec="seconds")

        cursor.execute("""
        INSERT INTO activity_history
        (activity, created_at)
        VALUES (?, ?)
        """, (activity, created_at))

        connection.commit()

        return cursor.lastrowid

    except sqlite3.Error as e:
        print("Error saving activity:", e)
        raise

    finally:
        if connection:
            connection.close()


# 8. GET RECENT ACTIVITIES
def get_recent_activities(limit=20):

    connection = None

    try:
        connection = sqlite3.connect(DB_PATH)

        connection.row_factory = sqlite3.Row

        cursor = connection.cursor()

        cursor.execute("""
        SELECT * FROM activity_history
        ORDER BY activity_id DESC
        LIMIT ?
        """, (limit,))

        activities = [dict(row) for row in cursor.fetchall()]

        return activities

    except sqlite3.Error as e:
        print("Error retrieving activities:", e)
        raise

    finally:
        if connection:
            connection.close()           