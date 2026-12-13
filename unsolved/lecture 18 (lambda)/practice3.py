# Given a list of numbers, use sorted() with a lambda to sort them from largest to
# smallest
numbers = [5, 2, 9, 1, 7]
sorted_numbers = sorted(numbers, key=lambda x: x, reverse=True)
print(sorted_numbers)