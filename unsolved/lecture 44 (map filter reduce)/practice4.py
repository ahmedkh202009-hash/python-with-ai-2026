# Keep only valid digit strings in ["12", "x", "7", "3.5", "40"], then convert and sum them. Expected: [12, 7, 40], total 59.
items = ["12", "x", "7", "3.5", "40"]
numbers = list(map(int, filter(str.isdigit, items)))
print(numbers)
print(sum(numbers))
