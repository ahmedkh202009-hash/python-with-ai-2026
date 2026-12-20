# Function containing a loop: Write a function that takes a list of numbers (recap from Lecture 11) as its ONLY parameter, and returns the largest number in that list — you must use a for loop INSIDE the function to check each number (do not use Python's built-in max() for this exercise, since the goal is practicing the loop-inside-function pattern)
def find_largest(numbers):
    largest = numbers[0]  
    for num in numbers:
        if num > largest:
            largest = num  
    return largest