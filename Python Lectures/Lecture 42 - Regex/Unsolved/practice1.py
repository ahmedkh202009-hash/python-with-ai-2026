# Change the text to "A got 7 and B got 100". Predict the list of matches.
import re

text = "A got 7 and B got 100"
print(re.findall(r"[0-9]+", text))
