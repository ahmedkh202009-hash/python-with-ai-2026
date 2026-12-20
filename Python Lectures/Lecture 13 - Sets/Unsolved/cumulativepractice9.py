# Given two lists of student names (some overlapping), convert both into sets and 
# use .intersection() to find students enrolled in both classes, 
# then print the result using a for loop with a numbered list format ("1. Name")

student_list1 = set(["Ali", "Ahmed", "Hassan", "Jared", "CJ"])
student_list2 = set (["Adam", "Ghani", "Abdullah", "Ali", "Hassan"])
print(f"students in both clases: {student_list1.intersection(student_list2)}")
num = 1
for student in student_list1.intersection(student_list2): 
    print(f"{num}. {student}")
    num = num + 1 