# Create a Door class with __enter__ (prints unlocking, returns self) and __exit__ (prints locking, returns False). Use it in a with block that prints inside.
class Door:
    def __enter__(self):
        print("unlocking")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("locking")
        return False


with Door():
    print("inside")
