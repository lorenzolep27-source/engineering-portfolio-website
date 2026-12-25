import sqlite3
from fastapi import HTTPException, Path
from typing import Annotated


# Defining function that queries database
def query(database: str, id: Annotated[int, Path(ge=1,le=50)]):
    conn = sqlite3.connect(database)
    conn.row_factory = sqlite3.Row

    row = conn.execute(
        "SELECT id, title, details FROM projects WHERE id = ?", (id,) # projects is hardcoded only for the scope of this project
    ).fetchone()
    conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail="Project Not Found")
    return dict(row)