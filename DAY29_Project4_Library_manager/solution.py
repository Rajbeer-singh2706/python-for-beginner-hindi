import json


class Book:
    def __init__(self, title, author, lent=False):
        self.title = title
        self.author = author
        self.lent = lent

    def __str__(self):
        status = "lent" if self.lent else "available"
        return f"{self.title} by {self.author} ({status})"


class Library:
    def __init__(self, filename):
        self.filename = filename
        self.books = []
        self.load()

    def load(self):
        try:
            with open(self.filename) as f:
                self.books = [Book(d["title"], d["author"], d["lent"]) for d in json.load(f)]
        except (FileNotFoundError, json.JSONDecodeError):
            self.books = []

    def save(self):
        data = [{"title": b.title, "author": b.author, "lent": b.lent} for b in self.books]
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=2)

    def add(self, title, author):
        if not title or not author:
            raise ValueError("Title and author are needed")
        self.books.append(Book(title, author))
        self.save()

    def find(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        raise ValueError("Book not found")

    def set_lent(self, title, lent):
        book = self.find(title)
        if book.lent == lent:
            raise ValueError("Already lent" if lent else "Not lent")
        book.lent = lent
        self.save()


def main():
    library = Library("library.json")
    while True:
        print("1 Add  2 List  3 Lend  4 Return  5 Quit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                library.add(input("Title: ").strip(), input("Author: ").strip())
                print("Added")
            elif choice == "2":
                for book in library.books:
                    print(book)
            elif choice in ("3", "4"):
                library.set_lent(input("Title: ").strip(), choice == "3")
                print("Done")
            elif choice == "5":
                print("Goodbye")
                break
            else:
                print("Choose 1 to 5")
        except ValueError as e:
            print(e)


main()
