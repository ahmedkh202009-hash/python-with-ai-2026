# Predict before you run. Write down what each line prints, then run it to check yourself:
from abc import ABC, abstractmethod


class Tool(ABC):
    @abstractmethod
    def use(self):
        pass

    @abstractmethod
    def clean(self):
        pass


class Hammer(Tool):
    def use(self):
        return "Hitting"


try:
    h = Hammer()
    print(h.use())
except TypeError:
    print("Hammer cannot be created")
