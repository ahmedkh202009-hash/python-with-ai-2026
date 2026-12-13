# Predict before you run. Write down what this prints, then run it:
def test(value):
    try:
        result = 10 / value
    except ZeroDivisionError:
        print("error branch")
        return "error"
    else:
        print("else branch")
        return "ok"
    finally:
        print("finally branch")


print(test(2))
print(test(0))
