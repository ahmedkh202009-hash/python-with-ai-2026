# Predict before you run. Write down what this prints, then run it:
from collections import Counter, defaultdict, deque

c = Counter("banana")
print(c["a"], c["z"], len(c))

d = defaultdict(int)
print(d["x"], len(d))
print(d.get("y"), len(d))

q = deque([1, 2, 3], maxlen=3)
q.append(4)
print(list(q))
print(Counter("aab") - Counter("abb"))
