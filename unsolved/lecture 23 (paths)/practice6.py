# (Combines: Lecture 11 lists, Lecture 22 file handling) — Write a program that safely writes a list of log entries to a file inside a "logs" folder, creating the folder first if needed with os.makedirs(..., exist_ok=True). 
import os 

os.makedirs("logs", exist_ok=True)
with open("logs/log.txt", "w") as f:
    log_entries = ["Entry 1", "Entry 2", "Entry 3"]
    for entry in log_entries:
        f.write(entry + "\n")