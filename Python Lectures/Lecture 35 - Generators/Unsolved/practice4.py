# Predict before you run. Write down what each line prints, then run it to check yourself:
def numbers():
    print("A")
    yield 1
    print("B")
    yield 2
    print("C")


g = numbers()
print("created")
print(next(g))
print(next(g))
print(list(g))
