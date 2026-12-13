# Make deque(range(1, 6)), rotate it 2 steps to the right, and print it as a list. Check: [4, 5, 1, 2, 3].
from collections import deque

d = deque(range(1, 6))
d.rotate(2)
print(list(d))
