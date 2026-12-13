# Wrap Exercise 3's call in a try/except AttributeError, so it prints a friendly message instead of crashing.
class Robot:
    pass


def run_greet(obj):
    obj.greet()


try:
    run_greet(Robot())
except AttributeError:
    print("This object can't greet")
