# @ syntax: Use @before_after on a function that prints Working.
def before_after(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper


@before_after
def work():
    print("Working")


work()
