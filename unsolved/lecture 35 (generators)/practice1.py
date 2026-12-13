# Write a generator function count_up(limit) that yields 1, 2, 3, ... up to and including limit. Loop over count_up(4) and print each number.
def count_up(limit):
    n = 1
    while n <= limit:
        yield n
        n += 1


for num in count_up(4):
    print(num)
