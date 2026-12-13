# Create the list colors = ["red", "green", "blue"]. Make an iterator from it, call next on it three times (printing each), and then call it a fourth time inside a try/except StopIteration.
colors = ["red", "green", "blue"]
it = iter(colors)

print(next(it))
print(next(it))
print(next(it))

try:
    print(next(it))
except StopIteration:
    print("No more colors")
