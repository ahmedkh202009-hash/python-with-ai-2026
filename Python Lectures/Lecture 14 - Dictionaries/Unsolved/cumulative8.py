# (Combines: Lecture 8 if/elif/else) — Using the scores_dict dictionary you just
# built in Exercise 7, 
# loop through it with .items(). 
# For each student, use if/elif/else
# to decide their letter grade using this rule: 90 or above = "A", 75 to 89 = "B", 60 to 74 =
# "C", below 60 = "F". 
# Print each student's name alongside their calculated grade, like:
# "Ali: B

scores_dict = {"Ali": 85, "Sara": 92, "Zain": 78}
for name, score in scores_dict.items():
    if score >= 90:
        grade = "A"
    elif score >= 75:
        grade = "B"
    elif score >= 60:
        grade = "C"
    else:
        grade = "F"
    print(f"{name}: {grade}")