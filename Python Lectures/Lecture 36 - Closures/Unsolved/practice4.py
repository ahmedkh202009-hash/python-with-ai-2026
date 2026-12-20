# Return a function: Create make_message() that returns a function show() which returns "Ready". Call the returned function.
def make_message():
    def show():
        return "Ready"
    return show


msg = make_message()
print(msg())
