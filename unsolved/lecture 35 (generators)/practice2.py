# Add a print("starting") as the first line of the body of your generator. Call count_up(4) WITHOUT looping, and print the type of the result. Explain why "starting" did not appear.
def count_up(limit):
    print("starting")
    n = 1
    while n <= limit:
        yield n
        n += 1


g = count_up(4)
print(type(g))

# the body doesn't run until you call next() or loop over it, calling it just makes the generator
