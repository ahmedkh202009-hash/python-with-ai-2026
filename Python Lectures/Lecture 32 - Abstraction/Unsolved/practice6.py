# (Combines: Lecture 15 comprehensions) -- Using the shapes from Exercise 6, use a list comprehension to build a list of the class names (type(shape).__name__) of only the shapes whose area is above a value of your choice.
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

names = [type(shape).__name__ for shape in shapes if shape.area() > 10]
print(names)
