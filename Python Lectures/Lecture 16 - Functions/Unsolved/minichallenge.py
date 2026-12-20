# "Grade Calculator Function" Challenge: Write a function called get_grade
#  that takes a numeric score as a parameter and 
# RETURNS the matching letter grade as a string ("A" for 90+, "B" for 75+, "C" for 60+, "F" otherwise) — 
# reusing the exact logic from Lecture 8's grading example, 
# but now properly packaged as a reusable function
#  that returns its answer instead of printing it directly.
#  Then, write a for loop (Lecture 9) 
# that calls this function on a list of AT LEAST 5 different scores,
#  and for each one, 
# prints the score alongside its calculated grade using an f-string,
#  like: "Score 85 -> Grade: B"

def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 60:
        return "C"
    else:
        return "F"

scores = [85, 92, 76, 65, 45]
for score in scores:
    grade = get_grade(score)
    print(f"Score {score} -> Grade: {grade}")