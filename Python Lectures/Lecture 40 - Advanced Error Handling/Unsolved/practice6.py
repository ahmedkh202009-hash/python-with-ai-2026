# (Lectures 9, 11: loops and lists) Given items = ["4", "x", "10", "?", "6"], convert each to an int inside a loop. Skip bad items, collecting each error message in a list. Print the total of the valid numbers (20) and the number of errors (2).
items = ["4", "x", "10", "?", "6"]
total = 0
errors = []

for item in items:
    try:
        total += int(item)
    except ValueError as e:
        errors.append(str(e))

print(total)
print(len(errors))
