# Count the letters in "mississippi" with Counter, and print .most_common(). Check: [('i', 4), ('s', 4), ('p', 2), ('m', 1)].
from collections import Counter

c = Counter("mississippi")
print(c.most_common())
