import os

with open(".env") as file:
    for line in file:
        line = line.strip()
        if line and not line.startswith("#"):
            key, value = line.split("=", 1)
            print(f"{key} = {value}")
            os.environ[key] = value