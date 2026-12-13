# (Combines: Lecture 20 error handling) — Write a program that tries to open a file using try/except FileNotFoundError, but BEFORE that, also demonstrates the proactive check using os.path.exists() — add a comment explaining the difference between the two approaches. 
import os 

if os.path.exists("example.txt"):
    with open("example.txt", "r") as f:
        content = f.read()
else:
    print("File not found.")

try:
    with open("example.txt", "r") as f:
        content = f.read()
        print(content)
except FileNotFoundError:
    print("File not found.")