# (Combines: Lecture 13 sets) — Rewrite Lecture 13's "unique word set" example (the
# one where we looped through a sentence's words and used .add() to build a set of
# unique lowercase words) using a SINGLE set comprehension line instead of the loop.
# Use this test sentence: "The Cat Sat on the Mat and the cat Ran". Print your
# resulting set, and confirm it correctly treats "The"/"the" and "Cat"/"cat" as duplicates

sentence = "The Cat Sat on the Mat and the cat Ran"
words = sentence.split()
unique_words = {word.lower() for word in words}
print(unique_words)