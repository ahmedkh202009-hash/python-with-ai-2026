# Create an abstract class Appliance with an abstract method turn_on(). Create two subclasses, Fan and Heater, each implementing it with a different printed message. Create one of each and call turn_on().
from abc import ABC, abstractmethod


class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass


class Fan(Appliance):
    def turn_on(self):
        print("Fan is spinning")


class Heater(Appliance):
    def turn_on(self):
        print("Heater is warming up")


Fan().turn_on()
Heater().turn_on()
