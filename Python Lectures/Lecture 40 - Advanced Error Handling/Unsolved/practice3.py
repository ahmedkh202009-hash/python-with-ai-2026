# Using nested try blocks like Part 2, print type(e.__context__).__name__, type(e.__cause__).__name__ (or the value itself when it's None), and e.__suppress_context__ for both a from e version and a from None version. Check your results: from e should give ValueError, ValueError, True. from None should give ValueError, None, True.
def show(e):
    cause = e.__cause__
    if cause is not None:
        cause = type(cause).__name__
    print(type(e.__context__).__name__, cause, e.__suppress_context__)


try:
    try:
        int("abc")
    except ValueError as e:
        raise ValueError("bad input") from e
except ValueError as e:
    show(e)

try:
    try:
        int("abc")
    except ValueError:
        raise ValueError("bad input") from None
except ValueError as e:
    show(e)
