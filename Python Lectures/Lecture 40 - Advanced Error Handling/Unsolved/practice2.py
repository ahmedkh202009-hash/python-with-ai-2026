# Write a function that logs a ZeroDivisionError and then re-raises it with a bare raise. Show that the caller still receives it.
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("log: tried to divide by zero")
        raise


try:
    divide(10, 0)
except ZeroDivisionError:
    print("caller got the ZeroDivisionError")
