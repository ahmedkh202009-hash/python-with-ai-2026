# Create a 4th class WITHOUT a greet method, pass it to run_greet, and read the exact AttributeError Python gives you.
class Robot:
    pass


def run_greet(obj):
    obj.greet()


run_greet(Robot())
