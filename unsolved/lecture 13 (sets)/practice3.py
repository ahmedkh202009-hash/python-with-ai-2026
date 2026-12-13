# Create two sets representing two groups of friends, and use .
# union() to find everyone combined, 
# and .intersection() to find mutual friends. 
friends1 = {"jared", "cj","ali","hassan","ahmed"}
friends2 = {"adam","ghani", "abdullah","ali","hassan"}
common_friends = friends2.intersection(friends1)
print(common_friends)