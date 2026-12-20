# Create a function run_greet(obj) that calls obj.greet(). Test it by passing in each of your 3 classes from Exercise 1.
class English:
    def greet(self):
        print("Hello")


class Arabic:
    def greet(self):
        print("Marhaba")


class Spanish:
    def greet(self):
        print("Hola")


def run_greet(obj):
    obj.greet()


run_greet(English())
run_greet(Arabic())
run_greet(Spanish())
