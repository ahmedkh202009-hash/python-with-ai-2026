# (Combines: Lecture 11 lists, Lecture 9 loops) -- Create 3 classes representing different employee types, each overriding a calculate_pay() method. Put them in a list, loop through, and print each one's calculated pay.
class Employee:
    def calculate_pay(self):
        return 0


class FullTime(Employee):
    def calculate_pay(self):
        return 3000


class PartTime(Employee):
    def calculate_pay(self):
        return 20 * 80


class Intern(Employee):
    def calculate_pay(self):
        return 800


staff = [FullTime(), PartTime(), Intern()]

for person in staff:
    print(person.calculate_pay())
