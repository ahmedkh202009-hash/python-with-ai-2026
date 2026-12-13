# Dictionary comprehension with zip(): Given students = ["Ali", "Sara",
# "Zain"] and grades = [85, 92, 78], use a dictionary comprehension with zip()
# to build a dictionary called student_grades, mapping each name to their grade. Print
# the result.

students = ["Ali", "Sara", "Zain"]
grades = [85, 92, 78]
student_grades = {student: grade for student, grade in zip(students, grades)}
print(student_grades)