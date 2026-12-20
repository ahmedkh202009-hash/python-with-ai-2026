# Basic function with return: Write a function called square that takes ONE number as a parameter and RETURNS its square (do not just print it — you must use return, so you can capture and reuse the result). 
# Call it with 3 different numbers, storing each result in a variable, 
# and print all 3 stored results. 
def square(n):
    return n ** 2

result_1 = square(5)
result_2 = square(10)
result3 = square(15)

print(result_1)
print(result_2)
print(result3)