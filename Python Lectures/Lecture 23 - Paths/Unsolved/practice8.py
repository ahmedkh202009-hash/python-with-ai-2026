# (Combines: Lecture 16 functions, Lecture 20 error handling) — Write a function called safe_read(filepath) that checks if the file exists first; if it does, read and return its content, and if not, raise FileNotFoundError with a clear custom message. 
import os 
def safe_read(filepath):
    if os.path.exists(filepath):
        with open(filepath, 'r') as file:
            return file.read()
    else:
        raise FileNotFoundError(f"The file '{filepath}' does not exist.")