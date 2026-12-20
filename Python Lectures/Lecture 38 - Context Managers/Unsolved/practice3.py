# Change your __exit__ so that it prints the three values it receives. Run it once with no error, and once with an error, and compare.
class Door:
    def __enter__(self):
        print("unlocking")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(exc_type, exc_value, traceback)
        print("locking")
        return False


with Door():
    print("inside")

try:
    with Door():
        raise ValueError("oops")
except ValueError:
    print("caught")
