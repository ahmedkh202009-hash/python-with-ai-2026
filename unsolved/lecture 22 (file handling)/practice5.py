# Try opening a file that already exists using "x" mode, and observe the FileExistsError it raises. Then try it again with a filename you're sure doesn't exist yet, and confirm it successfully creates the file this time.
try:
    with open('hobbies.txt', 'x') as file:
        file.write("New hobby\n")
except FileExistsError:
    print("The file 'hobbies.txt' already exists.")

try:
    with open('new_hobby.txt', 'x') as file:
        file.write("New hobby\n")
except FileExistsError:
    print("The file 'new_hobby.txt' already exists.")