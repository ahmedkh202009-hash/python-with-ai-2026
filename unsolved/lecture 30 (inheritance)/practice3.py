# Give Car its own __init__ that calls super().__init__(brand) AND sets a new attribute doors. Create a car and print both brand and doors.
class Vehicle:
    def __init__(self, brand):
        self.brand = brand


class Car(Vehicle):
    def __init__(self, brand, doors):
        super().__init__(brand)
        self.doors = doors


car = Car("Honda", 4)
print(car.brand)
print(car.doors)
