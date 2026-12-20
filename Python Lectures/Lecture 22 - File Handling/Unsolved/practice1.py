# Write 3 lines of your choice into a file called hobbies.txt, then reopen it and print each line separately.
with open('hobbies.txt', 'w') as file:
    file.write("Reading\n")
    file.write("Hiking\n")
    file.write("Cooking\n")

with open('hobbies.txt', 'r') as file:
    for line in file:
        print(line.strip())