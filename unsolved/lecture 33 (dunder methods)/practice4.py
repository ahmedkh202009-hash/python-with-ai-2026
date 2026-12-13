# Exercise 4 - Predict before running: predict all four outputs. Then compare.
class TagPredict:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        return isinstance(other, TagPredict) and self.name == other.name


a = TagPredict('python')
b = TagPredict('python')
print(a == b)
print(a is b)
print(a != b)
try:
    print(len({a, b}))
except TypeError:
    print('TypeError')
