# Raise an error inside your with block (catch it outside with try/except). Show that locking is still printed.
class Door:
    def __enter__(self):
        print("unlocking")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("locking")
        return False


try:
    with Door():
        print("inside")
        raise ValueError("something broke")
except ValueError as e:
    print("caught:", e)
