# 10. Write a program that reads a sentence from the user, 
# splits it into words, 
# lowercases each one, and builds a set of
# unique words — then print the total word count vs. the unique word count, showing how many
# were duplicates.

sentence = input("Enter a sentence: ")
words = set(sentence.split( ))
lowercase_words = {words.lower() }
unique_words = len(lowercase_words)
print(f"Number of unique words: {unique_words}")
print (f"word count: {len(sentence.split( ))}")