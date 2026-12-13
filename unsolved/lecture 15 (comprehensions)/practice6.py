# (Combines: Lecture 10 string methods) — Given the sentence sentence = "the
# quick brown fox jumps", first use .split() to break it into a list of words. THEN,
# in a separate line, use a list comprehension that applies .upper() (Lecture 10) to every
# word in that list, producing a new list of uppercase words. Print both the original word list
# and the new uppercase list, so you can compare them side by side.
sentence = "the quick brown fox jumps"
words = sentence.split()
uppercase_words = [word.upper() for word in words]
print("Original words:", words)
print("Uppercase words:", uppercase_words)