# Predict before you run. Write down what each line prints, then run it to check yourself:
class Vehicle:
    def honk(self):
        return "Beep"


class Car(Vehicle):
    def honk(self):
        return "Beep beep!"


class Truck(Vehicle):
    pass


print(Vehicle().honk())
print(Car().honk())
print(Truck().honk())
