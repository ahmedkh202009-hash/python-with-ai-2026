# Create a class Wallet with a private __cash attribute and a getter get_cash. Create one wallet and print its cash using the getter.
class Wallet:
    def __init__(self, cash):
        self.__cash = cash

    def get_cash(self):
        return self.__cash


my_wallet = Wallet(100)
print(my_wallet.get_cash())
