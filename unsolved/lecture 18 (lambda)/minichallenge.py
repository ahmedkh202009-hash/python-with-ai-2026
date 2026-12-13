# "Leaderboard Sorter" Challenge: Write a program with a list of dictionaries representing players in a game, each with a "name" and a "score". Use sorted() with a lambda to sort the players from highest score to lowest, then loop through the sorted list and print a proper leaderboard, showing each player's rank (starting from 1), name, and score, formatted using an f-string (e.g., "1. Ali - 950 points"). 

players = [
    {"name": "Ali", "score": 950},
    {"name": "Bob", "score": 870},
    {"name": "Charlie", "score": 920},
    {"name": "Diana", "score": 890}
]

ranked = sorted(players, key=lambda player: player["score"], reverse=True)

rank= 1
for player in ranked:
    print(f"{rank}. {player['name']} - {player['score']} points")
    rank = rank + 1