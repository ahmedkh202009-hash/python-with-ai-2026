# (Combines: Lecture 11 lists, Lecture 9 loops) -- Create a Shape parent and two children (Square, Circle) that each override area(). Put 4 mixed shapes in a list, loop through, and print each area.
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

for shape in shapes:
    print(shape.area())
