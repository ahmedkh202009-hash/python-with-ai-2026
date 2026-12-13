# (Combines: Lecture 11 lists, Lecture 9 loops) -- Create a class Employee with a private __salary and a getter/setter pair (setter rejects negative salaries). Create a list of 3 employees, use the setter to give each a raise, then loop through and print each one's salary using the getter.
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, amount):
        if amount < 0:
            print("Salary can't be negative")
        else:
            self.__salary = amount


employees = [Employee("Ali", 3000), Employee("Sara", 4000), Employee("Omar", 3500)]

for emp in employees:
    emp.set_salary(emp.get_salary() + 500)

for emp in employees:
    print(emp.name, emp.get_salary())
