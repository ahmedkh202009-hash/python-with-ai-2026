# Create a class with ONE public attribute and ONE private attribute, and write one sentence explaining why you chose to protect one but not the other (recap of Part 9's balanced approach).
class User:
    def __init__(self, username, password):
        self.username = username
        self.__password = password


user = User("ali123", "secret")
print(user.username)

# username is fine to show anyone but the password shouldn't be read or changed from outside
