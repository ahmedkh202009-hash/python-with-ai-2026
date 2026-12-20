# Create Point = namedtuple("Point", ["x", "y"]), make Point(3, 4), and print its distance from the origin, (x**2 + y**2) ** 0.5. Check: 5.0.
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print((p.x ** 2 + p.y ** 2) ** 0.5)
