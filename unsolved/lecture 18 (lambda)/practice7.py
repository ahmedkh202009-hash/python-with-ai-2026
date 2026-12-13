#  7. Given a list
# of words, use sorted() with a lambda based on len() (Lecture 10) to sort them by length,
# then again by reverse alphabetical order (no lambda needed for that second one — think about
# why). 
words = ["apple", "banana", "kiwi", "grape", "orange"]
sorted_by_length = sorted(words, key=lambda x: len(x))
sorted_by_reverse = sorted(words, reverse=True)
print(sorted_by_length)
print(sorted_by_reverse)