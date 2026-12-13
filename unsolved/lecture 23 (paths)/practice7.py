# (Combines: Lecture 9 loops) — Use os.listdir() to list everything in your current folder, then use a for loop to print only the items that are files (using os.path.isfile()), skipping any folders. 
import os 
for item in os.listdir("."):
    if os.path.isdir(item):
        print(item)