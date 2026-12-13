# *args practice: Write a function called multiply_all that accepts any number of arguments using *args, and returns the product of all of them multiplied together (start a result variable at 1, then loop through args multiplying it by each number). Test it by calling it with 2 numbers, then again with 5 numbers, confirming both calls work without changing the function itself.
def multiply_all(*args):
    result = 1
    for num in args:
        result *= num
    return result


print(multiply_all(2, 3))  # Expected output: 6
print(multiply_all(2, 3, 4, 5, 6))  # Expected output: 720