# Create EmptyBasketError(Exception). Write checkout(items) that raises it when the list items is empty, and otherwise returns how many items there are. Catch it and print the message.
class EmptyBasketError(Exception):
    pass


def checkout(items):
    if len(items) == 0:
        raise EmptyBasketError("Your basket is empty")
    return len(items)


print(checkout(["milk", "bread"]))

try:
    checkout([])
except EmptyBasketError as e:
    print(e)
