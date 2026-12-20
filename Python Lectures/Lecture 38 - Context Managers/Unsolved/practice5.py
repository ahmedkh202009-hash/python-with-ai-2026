# Rewrite your Door as a function using @contextmanager, with the yield inside try and the locking message in finally.
from contextlib import contextmanager


@contextmanager
def door():
    print("unlocking")
    try:
        yield
    finally:
        print("locking")


with door():
    print("inside")
