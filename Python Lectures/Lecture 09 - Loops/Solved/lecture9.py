# Example 3 (Hard): Filtering Numbers with break and continue Problem: Loop through numbers 1 to 20. Skip multiples of 3 (using continue), but stop the entire loop completely once you reach a number greater than 15 (using break). 
# Thought Process: For each number, first check the break condition (since it should stop everything). Then check the continue condition (since it should only skip that one number). 
# Anything that survives both checks gets printed. 
for i in range(1, 21):
    if i > 15:
        break
    elif i % 3 == 0:
        continue
    print(i)

