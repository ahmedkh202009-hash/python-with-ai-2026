# Build a small family: LibraryError as the base, with BookNotFoundError and BookAlreadyBorrowedError under it. Write a function that raises each one. Catch each separately, and then catch both with LibraryError.
class LibraryError(Exception):
    pass


class BookNotFoundError(LibraryError):
    pass


class BookAlreadyBorrowedError(LibraryError):
    pass


books = {"Dune": "available", "1984": "borrowed"}


def borrow(title):
    if title not in books:
        raise BookNotFoundError(f"{title} not found")
    if books[title] == "borrowed":
        raise BookAlreadyBorrowedError(f"{title} is already borrowed")
    books[title] = "borrowed"
    return f"You borrowed {title}"


try:
    borrow("Harry Potter")
except BookNotFoundError as e:
    print("Not found:", e)

try:
    borrow("1984")
except BookAlreadyBorrowedError as e:
    print("Borrowed:", e)

for title in ["Harry Potter", "1984"]:
    try:
        borrow(title)
    except LibraryError as e:
        print("Library error:", e)
