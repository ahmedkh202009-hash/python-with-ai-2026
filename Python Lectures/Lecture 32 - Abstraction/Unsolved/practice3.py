# Create a third subclass, Lamp, that deliberately forgets turn_on(). Try to create a Lamp, read the error, then fix it.
from abc import ABC, abstractmethod


class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass


class Lamp(Appliance):
    def turn_on(self):
        print("Lamp is on")


lamp = Lamp()
lamp.turn_on()
