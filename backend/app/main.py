from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app import db
import os
from dotenv import load_dotenv

# Loading .env file
load_dotenv()
from pathlib import Path

# Database directory (working in root folder)
database = os.getenv("database")

# Database directory (working in root folder)
database = os.getenv("database")

# Stop at startup if the database setting is missing or the file doesn't exist
if not database or not Path(database).is_file():
    raise RuntimeError(
        f"Database not found: {database}. Run python -m backend.sql.main first"
    )

# Creating app
app = FastAPI()

# Creating app
app = FastAPI()

# Adding CORS middleware to test between frontend and backend
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://127.0.0.1:3000", "http://127.0.0.1:8000"],
#     allow_methods=["GET"],      
#     allow_headers=["*"],
# )

# Creating root test GET
@app.get("/")
def root():
    return {"This is": "a test"}

# Creating GET for projects.
@app.get("/projects/{project_id}")
def get_project(project_id: int) -> dict:
    return db.query(database, project_id)