# Given a list of names, use sorted() with a lambda that sorts them by their last
# character (hint: use indexing with -1 inside the lambda)
names = ["Alice", "Bob", "Charlie", "Diana"]
sorted_names = sorted(names, key=lambda x: x[-1])
print(sorted_names)