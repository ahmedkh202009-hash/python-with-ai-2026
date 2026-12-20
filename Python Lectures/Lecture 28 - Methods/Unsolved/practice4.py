# Create a class Counter (like Example 2) but add a reset method that sets self.count back to 0. Increment it a few times, then reset it, and print the count to confirm.
class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1

    def reset(self):
        self.count = 0


c = Counter()
c.increment()
c.increment()
c.increment()
print(c.count)
c.reset()
print(c.count)
