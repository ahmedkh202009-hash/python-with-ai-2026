# Rewrite exercise 2 (division with two possible errors) to use a SINGLE except (ValueError, ZeroDivisionError): block instead of two separate except blocks, printing one shared friendly message for both cases.
try:
    num = int(input("Enter a number: "))
    print(100 / num)
except (ValueError, ZeroDivisionError):
    print("Please enter a number that isn't zero")
