# Exercise 3 - Basket length and truthiness. Write a Basket with a list and __len__. Predict len(b) and bool(b) both before and after adding an item.
class Basket:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def __len__(self):
        return len(self.items)


b = Basket()
print(len(b), bool(b))
b.add("apple")
print(len(b), bool(b))
