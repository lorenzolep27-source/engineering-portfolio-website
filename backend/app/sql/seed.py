import sqlite3
from pathlib import Path

# Project and file names
projectName = f""
projectFile = f"Test_project.txt"

conn = sqlite3.connect("data/projects.db")
cursor = conn.cursor()

# Read large text directly from a file
long_text = Path("content/", projectFile).read_text(encoding="utf-8")

cursor.execute(
    "INSERT INTO projects (title, details) VALUES (?, ?)",
    (projectName, long_text)
)

conn.commit()
conn.close()
