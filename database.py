
import sqlite3
from pathlib import Path

# Database location
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "student_tasks.db"


def get_connection():
    """Create a connection to the SQLite database."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def init_db():
    """Create the tasks table if it does not exist."""
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            subject TEXT NOT NULL,
            due_date TEXT NOT NULL,
            priority TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def add_task(title, subject, due_date, priority):
    """Add a new student task."""
    conn = get_connection()

    conn.execute("""
        INSERT INTO tasks (title, subject, due_date, priority)
        VALUES (?, ?, ?, ?)
    """, (title, subject, due_date, priority))

    conn.commit()
    conn.close()


def get_tasks():
    """Retrieve all student tasks."""
    conn = get_connection()

    cursor = conn.execute("""
        SELECT id, title, subject, due_date,
               priority, status, created_at
        FROM tasks
        ORDER BY due_date ASC
    """)

    tasks = cursor.fetchall()
    conn.close()

    return tasks


def update_task_status(task_id, status):
    """Update the status of a task."""
    conn = get_connection()

    conn.execute("""
        UPDATE tasks
        SET status = ?
        WHERE id = ?
    """, (status, task_id))

    conn.commit()
    conn.close()


def delete_task(task_id):
    """Delete a task."""
    conn = get_connection()

    conn.execute("""
        DELETE FROM tasks
        WHERE id = ?
    """, (task_id,))

    conn.commit()
    conn.close()

def edit_task(task_id, title, subject, due_date, priority):
    """Edit an existing student task."""
    conn = get_connection()

    conn.execute("""
        UPDATE tasks
        SET title = ?,
            subject = ?,
            due_date = ?,
            priority = ?
        WHERE id = ?
    """, (title, subject, due_date, priority, task_id))

    conn.commit()
    conn.close()
