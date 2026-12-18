import sqlite3
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:3000", "http://127.0.0.1:8000"],
    allow_methods=["GET"],      # add "POST", "PUT", "DELETE" as you build them
    allow_headers=["*"],
)

items = []

@app.get("/projects/{project_id}")
def get_book(project_id: int):
    conn = sqlite3.connect("projects.db")
    conn.row_factory = sqlite3.Row

    row = conn.execute(
        "SELECT id, title, details FROM projects WHERE id = ?", (project_id,)
    ).fetchone()
    conn.close()

    if row is None:
        raise HTTPException(status_code=404, detail="Project Not Found")
    return dict(row)