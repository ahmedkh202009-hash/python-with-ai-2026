# (Lecture 42: regular expressions) From "#Python #ai #python #AI #ai", find the hashtags with re.findall(r"#\w+", ...), lowercase them, and count them with Counter. Check: [('#ai', 3), ('#python', 2)].
import re
from collections import Counter

text = "#Python #ai #python #AI #ai"
tags = [tag.lower() for tag in re.findall(r"#\w+", text)]
print(Counter(tags).most_common())
