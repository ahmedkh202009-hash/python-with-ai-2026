# Find every number in "Box 12, Bag 3" using \d+.
import re

print(re.findall(r"\d+", "Box 12, Bag 3"))
