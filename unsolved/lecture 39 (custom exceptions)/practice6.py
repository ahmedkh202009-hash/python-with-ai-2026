# (Lectures 9, 11: loops and lists) Given ages = [12, -3, 40, 7, -1], write a loop that raises NegativeAgeError for negative ages, catches it, counts the problems, and prints the count of valid ages and the count of problems.
class NegativeAgeError(Exception):
    pass


ages = [12, -3, 40, 7, -1]
valid = 0
problems = 0

for age in ages:
    try:
        if age < 0:
            raise NegativeAgeError(f"{age} is negative")
        valid += 1
    except NegativeAgeError:
        problems += 1

print("valid:", valid)
print("problems:", problems)
