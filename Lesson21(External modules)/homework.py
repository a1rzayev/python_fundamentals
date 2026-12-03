from datetime import datetime, timedelta
from pathlib import Path
import random
import sqlite3

name = input("Homework name: ")
days = int(input("Deadline (days from today): "))

due_date = (datetime.now() + timedelta(days=days)).strftime("%Y-%m-%d")
task_id = random.randint(1000, 9999)  # 2000 Muradkhan # 2000 Ali
print(f"Task ID: {task_id} | Due: {due_date}")

folder = Path("tasks")
folder.mkdir(exist_ok=True)
db_path = folder / "tasks.db"

with sqlite3.connect(db_path) as conn:
    conn.execute(
        "CREATE TABLE IF NOT EXISTS tasks (task_id INTEGER, name TEXT, due_date TEXT)"
    )
    conn.execute(
        "INSERT INTO tasks (task_id, name, due_date) VALUES (?, ?, ?)",
        (task_id, name, due_date),
    )

print(f"Saved to {db_path}")