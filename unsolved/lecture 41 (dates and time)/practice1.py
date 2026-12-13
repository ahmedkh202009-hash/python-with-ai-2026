# Print the weekday name of date(2026, 12, 25) using strftime. Check: Friday.
from datetime import date

d = date(2026, 12, 25)
print(d.strftime("%A"))
