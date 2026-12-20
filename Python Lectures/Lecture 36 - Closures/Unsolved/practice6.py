# Challenge: Use to_power() to create a fourth-power function. What does it return for 2 and 3?
def to_power(exponent):
    def inner(number):
        return number ** exponent
    return inner


fourth = to_power(4)
print(fourth(2))
print(fourth(3))
