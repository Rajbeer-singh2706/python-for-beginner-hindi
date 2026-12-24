"""Day 29: Library manager (starter)."""
import json

FILE_NAME = "library.json"


class Book:
    kind = "Book"

    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = available

    # Step 1: add __str__ and to_dict


# Step 2: create EBook, a child class of Book


class Library:
    def __init__(self):
        self.books = []

    # Step 3: add(book), find(title), show()
    # Step 4: set_available(title, available)
    # Step 5: save() and load()


def main():
    # Step 6: load the library and show the menu in a while loop
    print("Library manager")


if __name__ == "__main__":
    main()
