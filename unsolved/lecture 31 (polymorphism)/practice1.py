# Create 3 unrelated classes (no shared parent), each with a method called greet that prints something different. Put one of each in a list, and loop through calling .greet() on each.
class English:
    def greet(self):
        print("Hello")


class Arabic:
    def greet(self):
        print("Marhaba")


class Spanish:
    def greet(self):
        print("Hola")


people = [English(), Arabic(), Spanish()]

for p in people:
    p.greet()
