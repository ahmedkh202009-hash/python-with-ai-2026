# Write a program that safely attempts to read a file that doesn't exist, catching FileNotFoundError gracefully. 
try:
    with open('non_existent_file.txt', 'r') as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("The file does not exist.")