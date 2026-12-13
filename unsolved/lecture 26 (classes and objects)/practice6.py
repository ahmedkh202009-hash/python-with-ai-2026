# (Combines: Lecture 11 lists, Lecture 9 loops) -- Create a class Student with a class attribute status = "Active". Create 5 student objects, store them in a list, override status to "Graduated" on 2 of them, then loop through the list and print each one's status.
class Student:
    status = "Active"


students = [Student(), Student(), Student(), Student(), Student()]
students[0].status = "Graduated"
students[3].status = "Graduated"

for student in students:
    print(student.status)
