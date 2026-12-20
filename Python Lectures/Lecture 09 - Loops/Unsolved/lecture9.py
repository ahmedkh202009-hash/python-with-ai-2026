for i in range (10,21):
    print(i)

# Problem 1:
# Use a for loop and range() to print the numbers 10 through 20.

for i in range(10, 21):
    print(i)

# Problem 2:
# Use a while loop to print "Hello" exactly 4 times.

count = 1

while count <= 4:
    print("Hello")
    count += 1

# Problem 3:
# Use a for loop with range(1, 11) to print only the even numbers,
# using continue to skip odd ones.

for i in range(1, 11):
    if i % 2 != 0:
        continue
    print(i)

# Problem 4:
# Write a while loop that keeps asking the user to enter a number,
# and stops (using break) as soon as they enter 0.

while True:
    number = int(input("Enter a number (0 to stop): "))

    if number == 0:
        break

    print("You entered:", number)

# Problem 5:
# Use a for loop to calculate and print the sum of all numbers
# from 1 to 100.

total = 0

for i in range(1, 101):
    total += i

print("The sum is:", total)