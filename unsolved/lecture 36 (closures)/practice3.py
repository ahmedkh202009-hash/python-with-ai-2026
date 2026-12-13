# Built-in: Use my_map(len, ["a", "abcd", "hi"]). Predict the list.
def my_map(func, items):
    results = []
    for item in items:
        results.append(func(item))
    return results


print(my_map(len, ["a", "abcd", "hi"]))
