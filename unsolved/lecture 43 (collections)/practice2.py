# Group the words of "the quick brown fox jumps over the lazy dog" by length, using defaultdict(list). Check: {3: ['the', 'fox', 'the', 'dog'], 5: ['quick', 'brown', 'jumps'], 4: ['over', 'lazy']}.
from collections import defaultdict

words = "the quick brown fox jumps over the lazy dog".split()
groups = defaultdict(list)

for word in words:
    groups[len(word)].append(word)

print(dict(groups))
