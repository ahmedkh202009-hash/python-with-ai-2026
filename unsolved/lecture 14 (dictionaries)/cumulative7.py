# (Combines: Lecture 11 lists, Lecture 12 tuples, unpacking) — You are given this list
# of tuples: students = [("Ali", 85), ("Sara", 92), ("Zain", 78)]. Write a
# for loop that unpacks each tuple into name and score, and uses those two unpacked
# variables to build a new dictionary called scores_dict, where each student's name
# becomes a key and their score becomes the value. Print scores_dict at the end
students = [("Ali", 85), ("Sara", 92), ("Zain", 78)]
scores_dict = {}
for name, score in students:
    scores_dict[name] = score
print(scores_dict)