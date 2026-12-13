# Print how many days there are between date(2026, 8, 14) and date(2026, 12, 25). Check: 133.
from datetime import date

start = date(2026, 8, 14)
end = date(2026, 12, 25)
print((end - start).days)
