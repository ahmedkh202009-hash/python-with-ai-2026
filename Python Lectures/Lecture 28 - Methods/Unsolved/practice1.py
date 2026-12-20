# Create a class Light with __init__ setting is_on = False, and two methods: turn_on (sets is_on = True) and turn_off (sets is_on = False). Create one light, and call both methods, printing is_on after each.
class Light:
    def __init__(self):
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False


light = Light()
light.turn_on()
print(light.is_on)
light.turn_off()
print(light.is_on)
