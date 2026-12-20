# (Combines: Lecture 23 paths) -- Use os.path.exists() (Lecture 23) to check whether a requirements.txt file exists in the current folder before trying to read it, printing an appropriate message either way.
import os

if os.path.exists("requirements.txt"):
    with open("requirements.txt", "r") as file:
        print(file.read())
else:
    print("requirements.txt not found")
