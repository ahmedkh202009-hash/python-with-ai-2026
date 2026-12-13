# Create a set of tuples (Lecture 12) representing (x, y) coordinates, 
# and use in to check if a specific coordinate exists in the set, 
# printing the result with an if/else (Lecture 8).

coordinates = {(1,2),(3, 4), (5, 6), (7, 8)}
if (3, 4) in coordinates:
    print("The coordinate (3, 4) is in the set.")
else:
    print("The coordinate (3, 4) is not in the set.") 