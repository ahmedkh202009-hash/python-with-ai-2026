# Import the random module using the alias rnd, and use rnd.randint() to simulate
# rolling a 6-sided die 5 times inside a loop.
import random as rnd
for i in range(5):
    print(rnd.randint(1, 6))
    print(i)