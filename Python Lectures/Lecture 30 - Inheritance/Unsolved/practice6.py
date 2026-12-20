# (Combines: Lecture 15 comprehensions) -- Using the 4 shapes from Exercise 6, use a list comprehension to build a list of only the shapes whose area() is above a value you choose.
class Shape:
    def area(self):
        return 0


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


shapes = [Square(2), Circle(3), Square(5), Circle(1)]

big = [shape for shape in shapes if shape.area() > 10]
for shape in big:
    print(shape.area())
