# Filtering: Given words = ["cat", "elephant", "dog", "hippopotamus",
# "ant"], use a list comprehension with a filtering if to create a new list called
# long_words, containing only words with MORE than 4 characters. Print the result

words = ["cat", "elephant", "dog", "hippopotamus", "ant"]
long_words = [word for word in words if len(word) > 4]
print(long_words)