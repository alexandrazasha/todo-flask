import sqlite3
from datetime import datetime

class TodoRepository:
    def __init__(self, db_path="todo.db"):
        self.db_path = db_path

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def init_db(self):
        with self.get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS todos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    done INTEGER DEFAULT 0,
                    created_at TEXT NOT NULL
                )
            """)

    def get_all(self):
        with self.get_connection() as conn:
            cursor = conn.execute(
                "SELECT id, title, done, created_at FROM todos ORDER BY id DESC"
            )
            return cursor.fetchall()

    def add(self, title):
        with self.get_connection() as conn:
            conn.execute(
                "INSERT INTO todos (title, done, created_at) VALUES (?, 0, ?)",
                (title, datetime.now().isoformat())
            )
    def toggle_done(self, todo_id):
        with self.get_connection() as conn:
            conn.execute(
                "UPDATE todos SET done = CASE WHEN done = 1 THEN 0 ELSE 1 END WHERE id = ?",
                (todo_id,)
            )

    def delete(self, todo_id):
        with self.get_connection() as conn:
            conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
