# Use \bcat\b to find whole-word cat in "cat catalog cat".
import re

print(re.findall(r"\bcat\b", "cat catalog cat"))
