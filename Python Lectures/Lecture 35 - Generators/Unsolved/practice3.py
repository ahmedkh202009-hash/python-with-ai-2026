# Create g = count_up(2). Call next(g) three times, catching the StopIteration on the third with try/except.
def count_up(limit):
    n = 1
    while n <= limit:
        yield n
        n += 1


g = count_up(2)
print(next(g))
print(next(g))

try:
    print(next(g))
except StopIteration:
    print("Generator is finished")
