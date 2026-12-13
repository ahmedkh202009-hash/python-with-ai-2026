# Print my_wallet.__dict__ and identify the real, mangled name Python gave your private attribute.
class Wallet:
    def __init__(self, cash):
        self.__cash = cash


my_wallet = Wallet(100)
print(my_wallet.__dict__)
# _Wallet__cash
