# Use search() to find 78 in "Score: 78 points" and print group() and span().
import re

m = re.search(r"\d+", "Score: 78 points")
print(m.group())
print(m.span())
