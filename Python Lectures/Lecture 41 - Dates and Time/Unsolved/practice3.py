# Parse "15/08/2026 18:45" with the format "%d/%m/%Y %H:%M", and print it as Saturday 15 August 2026, 06:45 PM.
from datetime import datetime

dt = datetime.strptime("15/08/2026 18:45", "%d/%m/%Y %H:%M")
print(dt.strftime("%A %d %B %Y, %I:%M %p"))
