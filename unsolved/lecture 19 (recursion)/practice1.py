# Write a recursive function that calculates the sum of all numbers from n down to 1 (like Example 1), and test it with at least 3 different values.
def sum_down_to_one(n):
    if n <= 1:
        return n
    else:
        return n + sum_down_to_one(n - 1)


print(sum_down_to_one(5))  # Expected output: 15
print(sum_down_to_one(3))  # Expected output: 6
print(sum_down_to_one(1))  # Expected output: 1