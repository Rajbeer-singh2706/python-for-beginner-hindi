"""Day 29: Library manager (solution)."""
import json

FILE_NAME = "library.json"


class Book:
    kind = "Book"

    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = available

    def __str__(self):
        status = "available" if self.available else "borrowed"
        return f"{self.title} by {self.author} ({self.kind}, {status})"

    def to_dict(self):
        return {"kind": self.kind, "title": self.title,
                "author": self.author, "available": self.available}


class EBook(Book):
    kind = "EBook"


class Library:
    def __init__(self):
        self.books = []

    def add(self, book):
        self.books.append(book)

    def find(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def set_available(self, title, available):
        book = self.find(title)
        if book is None:
            return "Book not found"
        if book.available == available:
            return "Already available" if available else "Already borrowed"
        book.available = available
        return "Returned" if available else "Borrowed"

    def show(self):
        if not self.books:
            print("No books yet")
        for number, book in enumerate(self.books, 1):
            print(f"{number}. {book}")

    def save(self):
        data = [book.to_dict() for book in self.books]
        with open(FILE_NAME, "w") as file:
            json.dump(data, file, indent=2)

    def load(self):
        try:
            with open(FILE_NAME) as file:
                data = json.load(file)
        except FileNotFoundError:
            return
        for item in data:
            cls = EBook if item["kind"] == "EBook" else Book
            self.add(cls(item["title"], item["author"], item["available"]))


def main():
    library = Library()
    library.load()
    while True:
        print("\n1 Add  2 List  3 Borrow  4 Return  5 Quit")
        choice = input("Choice: ").strip()
        if choice == "1":
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            if not title or not author:
                print("Title and author are required")
                continue
            if library.find(title):
                print("This title already exists")
                continue
            is_ebook = input("E-book? (y/n): ").strip().lower() == "y"
            cls = EBook if is_ebook else Book
            library.add(cls(title, author))
            library.save()
            print("Added")
        elif choice == "2":
            library.show()
        elif choice in ("3", "4"):
            title = input("Title: ").strip()
            print(library.set_available(title, choice == "4"))
            library.save()
        elif choice == "5":
            print("Goodbye")
            break
        else:
            print("Please enter a number from 1 to 5")


if __name__ == "__main__":
    main()
