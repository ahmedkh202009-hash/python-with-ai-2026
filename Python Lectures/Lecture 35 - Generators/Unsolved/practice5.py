# Write a list comprehension that builds the squares of 1 to 5. Then rewrite it as a generator expression. Show that you can loop over the generator expression only once, by calling list(...) on it twice.
squares_list = [x * x for x in range(1, 6)]
print(squares_list)

squares_gen = (x * x for x in range(1, 6))
print(list(squares_gen))
print(list(squares_gen))
