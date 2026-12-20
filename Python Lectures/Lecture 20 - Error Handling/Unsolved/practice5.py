# Write a try/except/else/finally block for any scenario of your choice, making sure all four parts are used meaningfully.
try:
    age = int(input("Enter your age: "))
except ValueError:
    print("Age must be a number")
else:
    print("Next year you will be", age + 1)
finally:
    print("Done")
