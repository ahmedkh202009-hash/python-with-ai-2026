# Using a fresh iterator over the same list, avoid StopIteration by using next(it, "none left") four times, and print each result.
colors = ["red", "green", "blue"]
it = iter(colors)

print(next(it, "none left"))
print(next(it, "none left"))
print(next(it, "none left"))
print(next(it, "none left"))
