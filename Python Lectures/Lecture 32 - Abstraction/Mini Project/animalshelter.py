# Task 1 — Create an Animal Class
# Create an abstract parent class named Animal.
# ● Every animal must have a name.
# ● Store the name using a double-underscore attribute (__name).
# ● Create a normal method called get_name() to retrieve the name.
# ● Define an abstract method called make_sound().

from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name

    @abstractmethod
    def make_sound(self):
        pass

    def __str__(self):
        return f"{self.get_name()} says {self.make_sound()}"


# Task 2 — Create Dog and Cat Classes
# Create two child classes named Dog and Cat.
# Both classes must inherit from Animal.
# Each class must implement its own version of make_sound().
# Expected sounds:

class Dog(Animal):
    def make_sound(self):
        return "Woof!"

class Cat(Animal):
    def make_sound(self):
        return "Meow!"

# Task 3 — Implement the __str__ Dunder Method
# Inside the Animal class, implement __str__ so that printing an animal shows its name and
# sound.
# For example:
# Tommy says Woof!

# Task 4 — Create a Shelter Class
# Create a class named Shelter that manages animals.
# It must provide:
# ● An empty list for storing animals.
# ● An add_animal() method to add animals.
# ● A show_animals() method to display all animals.
# ● A __len__ method so that len(shelter) returns the total number of animals.

class Shelter:
    def  __init__(self):
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)

    def show_animals(self):
        for animal in self.animals:
            print(animal)

    def __len__(self):
        return len(self.animals)

#     Task 5 — Create and Test Objects
# Create:
# ● A dog named Tommy.
# ● A cat named Kitty.
# Add both animals to the shelter.
# Display their details and the total number of animals.


tommy = Dog("Tommy")
kitty = Cat("Kitty")
shelter = Shelter()
shelter.add_animal(tommy)
shelter.add_animal(kitty)
shelter.show_animals()
print(f"Total animals in shelter: {len(shelter)}")
