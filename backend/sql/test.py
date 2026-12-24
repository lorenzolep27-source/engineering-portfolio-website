from pathlib import Path

project = "01-linux_home_server"

id, title = (project.split("-"))
title = title.replace("_", " ")

print(id, title)
