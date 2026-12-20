#  6. Ask the user to type 5 words one at a time using input() 
# (Lecture 7) in a loop (Lecture 9), 
# adding each into a set — 
# then print how many unique words were entered versus how many total entries were made. 
words1 =[]
for i in range(5):
    word = input("Enter a word: ")
    words1.append(word)
words = set(words1)
print(f"Unique words entered: {len(words)}")
print(f"Total entries made: {len(words1)}")

