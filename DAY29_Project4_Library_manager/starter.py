import json


class Book:
    def __init__(self, title, author, lent=False):
        # TODO: store the three values
        pass


class Library:
    def __init__(self, filename):
        self.filename = filename
        self.books = []
        self.load()

    def load(self):
        # TODO: read the JSON file, if it exists
        pass

    def save(self):
        # TODO: write the books as dictionaries
        pass

    def add(self, title, author):
        pass

    def find(self, title):
        pass

    def set_lent(self, title, lent):
        pass


def main():
    library = Library("library.json")
    # TODO: show a menu: 1 Add 2 List 3 Lend 4 Return 5 Quit


main()
