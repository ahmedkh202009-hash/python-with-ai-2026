# Create InvalidTemperatureError that stores the bad value and builds its message with super().__init__. Raise it for temperatures below -273.15, and print e.value in the handler.
class InvalidTemperatureError(Exception):
    def __init__(self, value):
        self.value = value
        super().__init__(f"{value} is below absolute zero")


def set_temp(temp):
    if temp < -273.15:
        raise InvalidTemperatureError(temp)
    return temp


try:
    set_temp(-300)
except InvalidTemperatureError as e:
    print(e)
    print(e.value)
