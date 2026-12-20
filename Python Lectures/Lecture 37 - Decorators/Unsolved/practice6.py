# Method: Decorate a class method Student.show_name(self) with a simple logging decorator.
def log(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


class Student:
    def __init__(self, name):
        self.name = name

    @log
    def show_name(self):
        print(self.name)


s = Student("Sara")
s.show_name()
