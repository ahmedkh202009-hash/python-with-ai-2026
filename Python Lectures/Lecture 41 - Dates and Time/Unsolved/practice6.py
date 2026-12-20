# (Lectures 9, 11, 20: loops, lists, errors) Given raw = ["01-01-2026", "32-01-2026", "15-03-2026", "abc"], use a loop and strptime with try/except to count the valid and invalid entries. Check: valid: 2 invalid: 2.
from datetime import datetime

raw = ["01-01-2026", "32-01-2026", "15-03-2026", "abc"]
valid = 0
invalid = 0

for text in raw:
    try:
        datetime.strptime(text, "%d-%m-%Y")
        valid += 1
    except ValueError:
        invalid += 1

print("valid:", valid, "invalid:", invalid)
