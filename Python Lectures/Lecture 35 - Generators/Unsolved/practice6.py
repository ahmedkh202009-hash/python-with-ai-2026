# (Combines: Lecture 9 loops, Lecture 11 lists) -- Write a generator evens(limit) that yields the even numbers from 0 up to limit. Loop over it and collect the numbers into a list.
def evens(limit):
    for n in range(0, limit + 1, 2):
        yield n


result = []
for n in evens(10):
    result.append(n)

print(result)
