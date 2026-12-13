# (Combines: Lecture 10 string methods) — Ask the user to type one full sentence
# using input(). Use .split() to break it into individual words. Then build a dictionary
# called word_lengths, where each word (only counting words longer than 3 characters
# — check this with len(word) > 3) becomes a key, and the VALUE is the length of that
# word (using len(word)). Print the final dictionary.

sentence = input("Enter a full sentence: ")
words = sentence.split()
word_lengths = {}

for word in words:
    if len(word) > 3:
        word_lengths[word] = len(word) #we are updating the dictionary

print(word_lengths)