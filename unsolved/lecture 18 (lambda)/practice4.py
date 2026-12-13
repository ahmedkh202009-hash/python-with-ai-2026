# Given a list of tuples representing (name, score), use .sort() with a lambda to sort the
# list by score, from lowest to highest
players = [("Alice", 85), ("Bob", 90), ("Charlie", 78), ("Diana", 95)]
players.sort(key=lambda x: x[1])
print(players)