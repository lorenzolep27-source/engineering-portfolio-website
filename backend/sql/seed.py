import sqlite3
from pathlib import Path
from dotenv import load_dotenv

def seed(project: str, databse: str):
    # Project and file names
    projectFile = project.replace("_", " ")

    # Connecting to databas 
    conn = sqlite3.connect(databse)
    cursor = conn.cursor()

    # Read large text directly from a file
    long_text = Path("content/", projectFile).read_text(encoding="utf-8")

    # Running sql command to insert new data
    cursor.execute(
        "INSERT INTO projects (title, details) VALUES (?, ?)",
        (project, long_text)
    )

    # Closes connection
    conn.commit()
    conn.close()
