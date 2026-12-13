# Check whether a file called "nonexistent.txt" exists using os.path.exists(), and print an appropriate message either way. 

import os 
print(os.path.exists("nonexistent.txt"))
if not os.path.exists("nonexistent.txt"):
    print("The file does not exist.")