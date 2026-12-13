# (Combines: Lecture 8 conditional logic, but as a relabeling if...else) — Given
# numbers = [-5, 0, 3, -2, 8, -1, 0], use a list comprehension with
# if...else (make sure it's the relabeling kind, NOT a filter — every number must
# remain in the output) to build a new list called signs, where each number becomes the
# STRING "positive", "negative", or "zero" depending on its value. Print the result
# and confirm it has exactly 7 items, matching the original list's length
numbers = [-5, 0, 3, -2, 8, -1, 0]
integers_signing = ["positive" if num > 0 else "negative" if num < 0 else "zero" for num in numbers]
print(integers_signing)