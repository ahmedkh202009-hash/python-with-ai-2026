# Basic wrapper: Write before_after(func) that prints Before, calls a zero-argument function, then prints After.
def before_after(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper


def hello():
    print("Hello")


hello = before_after(hello)
hello()
