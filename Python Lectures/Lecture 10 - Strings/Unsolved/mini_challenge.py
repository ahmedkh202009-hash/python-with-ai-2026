# "Palindrome Checker" Challenge: Write a program that asks the user to enter a word, and checks if it's a palindrome — a word that reads the same forwards and backwards (like "madam" or "level"). Use slicing with a step of -1 (word[::-1]) to reverse it, and compare the reversed version against the original (after using .lower() so capitalization doesn't cause a false mismatch). Print a clear message telling the user whether their word is a palindrome or not. 

user_input = input("Enter a string: ")
user_input.lower()
store = user_input.lower()
if store[::-1] == store:
    print("The string is a palindrome")
else:
    print("The string is not a palindrome")
