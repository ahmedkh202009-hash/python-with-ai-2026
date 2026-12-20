# Update and add: Using the SAME book dictionary from Exercise 1, 
# change the "year" to a different value (to practice that assigning to an EXISTING key updates it), 
# and then add a brand-new key called "pages" with a number of your choice (to practice that
# assigning to a NEW key creates it). 
# Print the dictionary after each change so you can
# # see the difference.



book = {"title": "Harry Potter ", "author": "jk rowling", "year": 2002, "genre": "Novel"}
book["year"] = 2001
book["pages"] = 5000
print(book)