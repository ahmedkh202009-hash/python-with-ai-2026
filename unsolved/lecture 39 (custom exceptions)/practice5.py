# Remove the super().__init__(...) line from your Exercise 2 class and run it again. What does print(e) show now, and why? (Part 4.)
class InvalidTemperatureError(Exception):
    def __init__(self, value):
        self.value = value


try:
    raise InvalidTemperatureError(-300)
except InvalidTemperatureError as e:
    print(e)
    print(e.value)

# print(e) just shows -300 now because the message was never passed to Exception, so it only has the raw value
