# Return values: Predict what happens if you delete return before func(*args, **kwargs).
def before_after(func):
    def wrapper(*args, **kwargs):
        print("Before")
        func(*args, **kwargs)
        print("After")
    return wrapper


@before_after
def add(a, b):
    return a + b


print(add(2, 3))
