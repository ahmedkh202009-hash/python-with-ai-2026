# Example 1 (Easy): Using iter() and next() on a String 
# Problem: Walk through the letters of "cat" by hand, and use a default for the end.

text = iter("cat")


print(next(text))
print(next(text))
print(next(text))
print(next(text,"end"))
print(next(text,"finished"))