# Extend exercise 1 to also handle division by zero, using two separate except blocks.
try:
    num = int(input("Enter a number: "))
    print(100 / num)
except ValueError:
    print("That's not a number")
except ZeroDivisionError:
    print("You can't divide by zero")
