# Given a file with multiple lines, use .readlines() and a loop to print each line along with its line number (e.g., "1: First line"). 
with open('hobbies.txt', 'r') as file:
    lines = file.readlines()
count = 1
for i in lines:
        print(f"{count}: {i.strip()}")
        count = count + 1