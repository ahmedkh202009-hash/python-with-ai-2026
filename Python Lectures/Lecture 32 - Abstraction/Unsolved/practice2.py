# Try to create Appliance() directly. Read the exact TypeError message, and write down in your own words what it's telling you.
from abc import ABC, abstractmethod


class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass


a = Appliance()

# you can't make an object from an abstract class, only from a child that has turn_on
