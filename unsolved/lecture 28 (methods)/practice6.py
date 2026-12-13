# (Combines: Lecture 11 lists, Lecture 9 loops) -- Create a class Player with __init__ setting score = 0, and a method add_points(self, points) that increases the score. Create a list of 3 players, give each a different number of points using their method, then loop through and print each player's final score.
class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0

    def add_points(self, points):
        self.score += points


players = [Player("Ali"), Player("Sara"), Player("Omar")]
players[0].add_points(30)
players[1].add_points(75)
players[2].add_points(60)

for player in players:
    print(player.name, player.score)
