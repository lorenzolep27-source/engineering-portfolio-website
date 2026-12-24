import os
import sqlite3
from pathlib import Path

def seed(project: str, database: str, content: str | None = None, table: str = "projects"):
    # Content folder: use the one passed in, otherwise the one from .env
    if content is None:
        content = os.getenv("content")

    # Title for display: "Linux_Home_Server.md" -> "Linux Home Server"
    title = Path(project).stem.replace("_", " ")

    # Read large text directly from the real file name
    long_text = Path(content, project).read_text(encoding="utf-8")

    # Connecting to database
    conn = sqlite3.connect(database)
    cursor = conn.cursor()

    # Update the row if this project was already seeded, otherwise insert it,
    # so running the seed again doesn't create duplicates.
    # Table names can't be ? parameters, so it goes in with an f-string.
    cursor.execute(f'UPDATE "{table}" SET details = ? WHERE title = ?', (long_text, title))
    if cursor.rowcount == 0:
        cursor.execute(
            f'INSERT INTO "{table}" (title, details) VALUES (?, ?)',
            (title, long_text)
        )

    # Closes connection
    conn.commit()
    conn.close()
