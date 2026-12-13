# Without running it, write what print(timedelta(minutes=135)) shows, and the value of its .seconds. Then check. Check values: 2:15:00 and 8100.
from datetime import timedelta

t = timedelta(minutes=135)
print(t)
print(t.seconds)
