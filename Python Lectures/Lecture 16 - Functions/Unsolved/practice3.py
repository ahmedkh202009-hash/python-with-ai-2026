# Default parameter: Write a function called full_name that takes a first_name parameter (required)
#  and a last_name parameter with a DEFAULT value of "" (empty string), 
# and returns them combined with a space between them. Test it TWICE: once calling it with both arguments, 
# and once calling it with only first_name — confirm the second call doesn't crash, 
# and produces a sensible result (even if it has a trailing space)


def full_name(first_name, last_name=""):
    return f"{first_name} {last_name}"


print(full_name("John", "Doe"))


print(full_name("John"))