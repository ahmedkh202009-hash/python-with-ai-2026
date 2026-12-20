# Metadata: Decorate a function welcome(name) that has a docstring. Print welcome.__name__ and welcome.__doc__ before and after adding @wraps.
from functools import wraps


def no_wraps(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


def with_wraps(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


@no_wraps
def welcome(name):
    """Says welcome to the user"""
    print(f"Welcome {name}")


print(welcome.__name__)
print(welcome.__doc__)


@with_wraps
def welcome(name):
    """Says welcome to the user"""
    print(f"Welcome {name}")


print(welcome.__name__)
print(welcome.__doc__)
