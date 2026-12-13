# Add a setter set_cash to your Wallet that rejects any negative value, printing a message if rejected. Test it with both a valid and an invalid value.
class Wallet:
    def __init__(self, cash):
        self.__cash = cash

    def get_cash(self):
        return self.__cash

    def set_cash(self, amount):
        if amount < 0:
            print("Cash can't be negative")
        else:
            self.__cash = amount


my_wallet = Wallet(100)
my_wallet.set_cash(250)
print(my_wallet.get_cash())
my_wallet.set_cash(-50)
print(my_wallet.get_cash())
