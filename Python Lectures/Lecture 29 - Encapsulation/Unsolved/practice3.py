# Try accessing __cash directly from outside your Wallet object (like my_wallet.__cash), and read the exact AttributeError Python gives you.
class Wallet:
    def __init__(self, cash):
        self.__cash = cash


my_wallet = Wallet(100)
print(my_wallet.__cash)
