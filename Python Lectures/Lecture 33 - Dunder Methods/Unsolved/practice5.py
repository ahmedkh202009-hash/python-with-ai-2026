# Exercise 5 - Vector addition. Define a Vector with x and y. Add __add__ that returns a new Vector and returns NotImplemented for unsupported types. Test vector + vector, then vector + 5 (catch the TypeError).
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


v1 = Vector(1, 2)
v2 = Vector(3, 4)
print(v1 + v2)

try:
    print(v1 + 5)
except TypeError as e:
    print("Can't add that:", e)
