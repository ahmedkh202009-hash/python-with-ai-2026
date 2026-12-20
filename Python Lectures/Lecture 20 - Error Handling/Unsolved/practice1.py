# Write a try/except block that asks the user for a number and safely handles the case where they type non-numeric text.
try:
    num = int(input("Enter a number: "))
    print("You entered", num)
except ValueError:
    print("That's not a number")
