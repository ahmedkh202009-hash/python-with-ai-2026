# Given a list of dictionaries representing books (each with a "title" and a "pages"
# key), use sorted() with a lambda to sort the books by page count.
books = [
    {"title": "Book A", "pages": 200},
    {"title": "Book B", "pages": 150},
    {"title": "Book C", "pages": 300}
]
sorted_books = sorted(books, key=lambda x: x["pages"])
print(sorted_books)