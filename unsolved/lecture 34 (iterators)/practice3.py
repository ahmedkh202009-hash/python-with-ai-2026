# Prove that a list is an iterable but not an iterator: call next(colors) and read the TypeError, then show iter(colors) is colors.
colors = ["red", "green", "blue"]

try:
    next(colors)
except TypeError as e:
    print(e)

print(iter(colors) is colors)
