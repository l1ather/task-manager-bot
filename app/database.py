import sqlite3
from .config import DB_PATH

def get_conn():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            title TEXT,
            category TEXT,
            deadline TEXT,
            reminder TEXT,
            status TEXT
        )
        """
    )
    conn.commit()
    conn.close()


def add_task(user_id: int, title: str, category: str, deadline: str, reminder: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO tasks (user_id, title, category, deadline, reminder, status) VALUES (?, ?, ?, ?, ?, 'new')",
        (user_id, title, category, deadline, reminder)
    )
    conn.commit()
    conn.close()


def get_tasks(user_id: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, title, category, deadline, reminder, status FROM tasks WHERE user_id=?", (user_id,))
    rows = cur.fetchall()
    conn.close()
    return rows


def update_task_status(task_id: int, status: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE tasks SET status=? WHERE id=?", (status, task_id))
    conn.commit()
    conn.close()


def delete_task(task_id: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    conn.commit()
    conn.close()