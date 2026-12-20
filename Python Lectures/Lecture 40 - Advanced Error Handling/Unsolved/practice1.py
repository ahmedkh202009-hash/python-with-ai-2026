# Write parse_age(text) that translates a ValueError into your own InvalidAgeError using from. In the caller, print the message and type(e.__cause__).__name__.
class InvalidAgeError(Exception):
    pass


def parse_age(text):
    try:
        return int(text)
    except ValueError as e:
        raise InvalidAgeError(f"'{text}' is not a valid age") from e


try:
    parse_age("abc")
except InvalidAgeError as e:
    print(e)
    print(type(e.__cause__).__name__)
