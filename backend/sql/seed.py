import sqlite3
from pathlib import Path

# Project and file names
projectName = f"Personal Landing Site"
projectFile = f"Personal_Landing_site.md"

# Connecting to databas 
conn = sqlite3.connect("data/projects.db")
cursor = conn.cursor()

# Read large text directly from a file
long_text = Path("content/", projectFile).read_text(encoding="utf-8")

# Running sql command to insert new data
cursor.execute(
    "INSERT INTO projects (title, details) VALUES (?, ?)",
    (projectName, long_text)
)

# Closes connection
conn.commit()
conn.close()
