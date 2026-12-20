# (Combines: Lecture 20 error handling) -- Write a class IgnoreErrors whose __init__ takes an error type. Its __exit__ should suppress only that type. Test it with a ValueError (suppressed) and a ZeroDivisionError (not suppressed).
class IgnoreErrors:
    def __init__(self, error_type):
        self.error_type = error_type

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return exc_type is not None and issubclass(exc_type, self.error_type)


with IgnoreErrors(ValueError):
    int("abc")
print("ValueError was ignored")

try:
    with IgnoreErrors(ValueError):
        print(10 / 0)
except ZeroDivisionError:
    print("ZeroDivisionError was not ignored")
