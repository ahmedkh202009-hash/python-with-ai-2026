# Create a Vehicle parent whose __init__ sets brand, with a method honk that prints a generic message. Create a Car child with no new code, and call honk on a Car object to prove it was inherited.
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def honk(self):
        print("Beep!")


class Car(Vehicle):
    pass


car = Car("Toyota")
car.honk()
