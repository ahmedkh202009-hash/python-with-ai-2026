# (Combines: Lecture 11 lists, Lecture 9 loops) -- Create an abstract Shape with an abstract area(). Build Square, Circle, and Triangle subclasses. Put one of each in a list, loop through, and print each shape's area.
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


shapes = [Square(4), Circle(2), Triangle(6, 3)]

for shape in shapes:
    print(shape.area())
