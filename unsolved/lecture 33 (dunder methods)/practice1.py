# Exercise 1 - Book friendly output. Create a Book class with title and author. Add __str__ to return "<title> by <author>". Check print(book), str(book), and f"{book}".
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"


book = Book("1984", "George Orwell")
print(book)
print(str(book))
print(f"{book}")
