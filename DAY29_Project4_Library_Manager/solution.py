import json

FILE_NAME = "library.json"

class Book:
    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = available

    def __str__(self):
        status = "available" if self.available else "issued"
        return f"{self.title} by {self.author} ({status})"

    def to_dict(self):
        return {"title": self.title, "author": self.author,
                "available": self.available}

class Library:
    def __init__(self):
        self.books = self.load()

    def load(self):
        try:
            with open(FILE_NAME) as file:
                return [Book(**item) for item in json.load(file)]
        except FileNotFoundError:
            return []

    def save(self):
        with open(FILE_NAME, "w") as file:
            json.dump([b.to_dict() for b in self.books], file, indent=2)

    def add(self, title, author):
        self.books.append(Book(title, author))
        self.save()

    def issue(self, title):
        for book in self.books:
            if book.title.lower() == title.lower() and book.available:
                book.available = False
                self.save()
                return True
        return False

    def show(self):
        for book in self.books:
            print(book)

def main():
    library = Library()
    library.add("Godan", "Premchand")
    library.add("Gitanjali", "Tagore")
    print(library.issue("godan"))
    print(library.issue("godan"))
    library.show()

if __name__ == "__main__":
    main()
