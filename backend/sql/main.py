from backend.sql.schema import schema
from backend.sql.seed import seed
import os
from dotenv import load_dotenv

load_dotenv()

database = os.getenv("database")
content = os.getenv("content")

# Table to create and seed (change to "projects" for the real table)
table = "test"

# Get only file names (excludes subfolders), sorted so ids stay in the same order
files = sorted(
    f for f in os.listdir(content)
    if os.path.isfile(os.path.join(content, f))
)


schema(table, database)

for f in files:
    seed(f, database, table=table)
