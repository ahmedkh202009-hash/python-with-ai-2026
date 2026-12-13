# Add a NEW method open_trunk only to Car. Prove a Car object can call it and a plain Vehicle object cannot (read the AttributeError).
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def honk(self):
        print("Beep!")


class Car(Vehicle):
    def open_trunk(self):
        print("Trunk is open")


car = Car("Toyota")
car.open_trunk()

v = Vehicle("Generic")
v.open_trunk()
