# Predict before you run. Write down what this prints, then run it:
from datetime import date, timedelta

a = date(2026, 3, 1) - timedelta(days=1)
b = timedelta(hours=36)

print(a)
print(b.days, b.seconds)
print(b.total_seconds())
print(date(2026, 1, 31) + timedelta(days=30))
