# Create a class with one attribute, make two objects from it, and use is to confirm they are two separate objects even though they came from the same class.
class Car:
    color = "red"


car1 = Car()
car2 = Car()
print(car1 is car2)
