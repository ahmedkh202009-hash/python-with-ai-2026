# Write a Countdown iterator class like Part 9. Loop over one with for, then call list() on the same object again. In one sentence, explain why the second result is empty.
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


c = Countdown(3)
for n in c:
    print(n)

print(list(c))

# it's empty because the iterator already got used up in the for loop and doesn't reset
