# Arguments: Upgrade that decorator to work with add(a, b). Confirm that both positional and keyword arguments work.
def before_after(func):
    def wrapper(*args, **kwargs):
        print("Before")
        result = func(*args, **kwargs)
        print("After")
        return result
    return wrapper


@before_after
def add(a, b):
    return a + b


print(add(2, 3))
print(add(a=4, b=6))
