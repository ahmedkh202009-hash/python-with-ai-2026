# Create a class Greeter with a method greet(self, other_name) that prints a personalized greeting combining self's own name AND the other_name parameter.
class Greeter:
    def __init__(self, name):
        self.name = name

    def greet(self, other_name):
        print(f"Hi {other_name}, I'm {self.name}")


g = Greeter("Ali")
g.greet("Sara")
