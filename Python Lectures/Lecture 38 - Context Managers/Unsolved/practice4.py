# Predict before you run. Write down what this prints, then run it to check yourself:
class Tag:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        print("enter", self.name)
        return self

    def __exit__(self, *args):
        print("exit", self.name)
        return False


try:
    with Tag("A"):
        with Tag("B"):
            print("working")
            raise ValueError("oops")
except ValueError:
    print("caught")
