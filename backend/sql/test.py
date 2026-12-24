import os

folder_path = "content"

# Get only file names (excludes subfolders)
files = [
    f for f in os.listdir(folder_path) 
    if os.path.isfile(os.path.join(folder_path, f))
]

print(files)
