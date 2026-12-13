# "Grade Labeler" Challenge: Given a list of exam scores, use a SINGLE list comprehension
# with an if...else expression (the relabeling kind — every score must remain in the output,
# none should be filtered out) to create a new list of labels: "Pass" for scores 50 and above,
# "Fail" for anything below 50. Print both the original scores list and the new labels list side by
# side (on separate print() lines) so the transformation is clear, and manually verify at least 2 of
# the labels by checking them against the original scores.

exam_scores = [45, 67, 89, 34, 56, 78, 12, 90]
grade_labels = ["Pass" if score >= 50 else "Fail" for score in exam_scores]
print("Exam Scores:", exam_scores)
print("Grade Labels:", grade_labels)
