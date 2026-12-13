# Set comprehension: Given names = ["Ali", "Ahmed", "Sara", "Ayesha",
# "Bilal"], use a SET comprehension to build a set of just the first letters of each name.
# Print the result and count how many unique starting letters exist.

names = ["Ali", "Ahmed", "Sara", "Ayesha", "Bilal"]
first_letters = {name[0] for name in names}
print(first_letters)
print(len(first_letters))