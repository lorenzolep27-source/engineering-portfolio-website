# from seed import seed
from schema import schema
import os
from dotenv import load_dotenv

load_dotenv()

database = os.getenv("database")
content = os.getenv("content")

# Get only file names (excludes subfolders)
files = [
    f for f in os.listdir(content) 
    if os.path.isfile(os.path.join(content, f))
]


schema.schema("test")

