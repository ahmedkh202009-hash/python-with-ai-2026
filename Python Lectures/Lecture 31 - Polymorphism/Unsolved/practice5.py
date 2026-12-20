# Create a Calculator class and deliberately define the SAME method name twice with different parameter counts, proving (like Part 8) that the second definition replaces the first, not adds to it.
class Calculator:
    def add(self, a, b):
        return a + b

    def add(self, a, b, c):
        return a + b + c


calc = Calculator()
print(calc.add(1, 2, 3))
print(calc.add(1, 2))
