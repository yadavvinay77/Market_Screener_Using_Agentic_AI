import os

dirs = ["pages", "utils", "data"]

for d in dirs:
    os.makedirs(d, exist_ok=True)
    print(f"Ensured: {d}/")

print("Setup completed.")
