# (Combines: Lecture 22 file handling) -- After creating requirements.txt with pip freeze, write a Python program that opens and reads that file, printing each listed package on its own line using for line in file: (Lecture 22).
with open("requirements.txt", "r") as file:
    for line in file:
        print(line.strip())
