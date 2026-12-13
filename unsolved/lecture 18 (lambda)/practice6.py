# Write a function called make_power that takes a number exponent and returns a
# lambda which raises any given number to that exponent (e.g., make_power(2) should
# give you a lambda that squares numbers, make_power(3) a lambda that cubes them).
# Test it by creating square and cube from it, and calling both with the same input
# number.
def make_power(exponent):
    return lambda x: x ** exponent

square = make_power(2)
cube = make_power(3)

print(square(5))  
print(cube(5))    