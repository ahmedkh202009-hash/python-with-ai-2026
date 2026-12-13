# Exercise 2 - Book inside a list. Add __repr__ that looks like Book('1984', 'George Orwell'). Print [book1, book2]. Explain: Why does the list output differ from print(book1)?
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"

    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r})"


book1 = Book("1984", "George Orwell")
book2 = Book("Dune", "Frank Herbert")
print(book1)
print([book1, book2])

# a list shows its items with __repr__, print on its own uses __str__
