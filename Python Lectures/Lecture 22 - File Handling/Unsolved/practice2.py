# Use append mode to add a 4th line to hobbies.txt without erasing the previous 3, then read and print the full updated file. 
with open('hobbies.txt', 'w') as file:
    file.write("Reading\n")
    file.write("Hiking\n")
    file.write("Cooking\n")

with open('hobbies.txt', 'a') as file:
    file.write("Swimming\n")

with open('hobbies.txt', 'r') as file:
    for line in file:
        print(line.strip())