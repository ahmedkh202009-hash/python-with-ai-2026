# Pass a function: Write triple(n) and pass it to my_map() for [2, 4, 6]. Expected: [6, 12, 18].
def my_map(func, items):
    results = []
    for item in items:
        results.append(func(item))
    return results


def triple(n):
    return n * 3


print(my_map(triple, [2, 4, 6]))
