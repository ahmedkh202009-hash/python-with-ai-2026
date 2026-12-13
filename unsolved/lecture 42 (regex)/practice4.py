# Write a pattern for exactly five ASCII digits.
import re

pattern = r"[0-9]{5}"
print(re.fullmatch(pattern, "12345"))
print(re.fullmatch(pattern, "1234"))
print(re.fullmatch(pattern, "123456"))
