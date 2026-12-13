# Write a program that safely accesses a value from a dictionary using a user-provided key, catching KeyError gracefully.
ages = {"ali": 20, "sara": 22, "omar": 19}

try:
    name = input("Enter a name: ")
    print(ages[name])
except KeyError:
    print("Name not found")
