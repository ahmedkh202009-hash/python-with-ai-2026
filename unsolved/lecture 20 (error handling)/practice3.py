# Write a program that safely accesses an item from a list using a user-provided index, catching IndexError gracefully.
fruits = ["apple", "banana", "mango"]

try:
    i = int(input("Enter an index: "))
    print(fruits[i])
except IndexError:
    print("That index doesn't exist")
