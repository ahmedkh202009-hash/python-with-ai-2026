# Boolean-returning function: Write a function called is_even that takes a number and 
# RETURNS True if it's even, False otherwise (use the % operator from Lecture 6). 
# Test it by calling it inside an if statement (Lecture 8) directly, like if is_even(4):, 
# and print an appropriate message based on the result. 

def is_even(n):
    return n % 2 == 0

is_even(4)
print(is_even(5))

if is_even(4):
    print("4 is even")

