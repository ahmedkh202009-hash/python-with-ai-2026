# Create a class with a method that calls ANOTHER method on self (like Part 8's summary calling get_balance), and prove both methods work correctly together.
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def summary(self):
        print(f"{self.width} x {self.height} = {self.area()}")


r = Rectangle(4, 5)
print(r.area())
r.summary()
