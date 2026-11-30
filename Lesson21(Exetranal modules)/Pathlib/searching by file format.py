from pathlib import Path

folder = Path("Lesson20(SQLite)")

for file in folder.glob("*.py"):
    print(file)