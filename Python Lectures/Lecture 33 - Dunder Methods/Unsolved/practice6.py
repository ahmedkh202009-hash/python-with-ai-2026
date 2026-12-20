# Exercise 6 - Lists and loops (Lectures 9 & 11): Create three Book objects with __str__ and __repr__. Loop and print one at a time, then print the list. What changed?
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"

    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r})"


books = [Book("1984", "George Orwell"), Book("Dune", "Frank Herbert"), Book("Emma", "Jane Austen")]

for book in books:
    print(book)

print(books)

# in the loop it uses __str__, when printing the whole list it uses __repr__
