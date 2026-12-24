import sqlite3
import os
from dotenv import load_dotenv

database = os.getenv("database")

def schema(project: str):
    conn = sqlite3.connect(database)
    cursor = conn.cursor()
    
    # Running sql command to create project table
    cursor.execute(
        "CREATE TABLE (?) (id INTEGER PRIMARY KEY, title TEXT NOT NULL, details TEXT NOT NULL);",
        (project)
        )

    conn.commit()
    conn.close()