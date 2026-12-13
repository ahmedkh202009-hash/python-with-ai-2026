# (Combines: Lecture 9 loops, Lecture 11 lists) -- Write an Evens class (iterable, with a separate iterator class like Part 10) that produces even numbers from 0 up to a limit. Loop over it and collect the numbers into a list.
class EvensIterator:
    def __init__(self, limit):
        self.limit = limit
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration
        value = self.current
        self.current += 2
        return value


class Evens:
    def __init__(self, limit):
        self.limit = limit

    def __iter__(self):
        return EvensIterator(self.limit)


result = []
for n in Evens(10):
    result.append(n)

print(result)
