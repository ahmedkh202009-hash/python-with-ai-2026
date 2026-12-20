# Create a class Circle with __init__ requiring radius, and a method area that returns math.pi * radius * radius (recap of the math module from Lecture 24 -- more precise than hardcoding 3.14). Create 2 circles with different radii and print both areas.
import math


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius


c1 = Circle(2)
c2 = Circle(5)
print(c1.area())
print(c2.area())
