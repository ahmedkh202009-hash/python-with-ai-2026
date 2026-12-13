# Create product(numbers) using reduce and multiply [2,3,4]. Also handle an empty list correctly.
from functools import reduce


def product(numbers):
    return reduce(lambda a, b: a * b, numbers, 1)


print(product([2, 3, 4]))
print(product([]))
