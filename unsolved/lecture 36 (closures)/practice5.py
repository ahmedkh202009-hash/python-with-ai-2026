# Closure: Write make_multiplier(factor) so that times_three = make_multiplier(3) and times_three(7) returns 21.
def make_multiplier(factor):
    def multiply(n):
        return n * factor
    return multiply


times_three = make_multiplier(3)
print(times_three(7))
