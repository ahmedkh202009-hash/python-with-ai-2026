# (Combines: Lecture 14 nested access + comprehensions) — Given this list of
# dictionaries: people = [{"name": "Ali", "age": 25}, {"name": "Sara",
# "age": 17}, {"name": "Zain", "age": 30}, {"name": "Hina", "age":
# 16}], use a list comprehension to build a new list called adult_names, containing
# ONLY the "name" values of people whose "age" is 18 or above (this needs BOTH an
# expression that reaches into each dictionary with ["name"], AND a filtering if that
# checks ["age"] >= 18). Print adult_names and confirm it contains exactly 2 names
# (Ali and Zain), since Sara and Hina are both under 18.

people = [{"name": "Ali", "age": 25}, {"name": "Sara", "age": 17}, {"name": "Zain", "age": 30}, {"name": "Hina", "age": 16}]
adult_names = [person["name"] for person in people if person["age"] >= 18]
print(adult_names)