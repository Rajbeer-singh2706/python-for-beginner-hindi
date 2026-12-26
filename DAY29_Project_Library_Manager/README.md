# Day 29: Project 4: Library manager

## 1. Learning objectives
- Build a menu program from classes.
- Choose a function from a dictionary instead of a long `if`.
- Use a child class for e-books.
- Save books to a JSON file and load them again.
- Handle a missing file and wrong input.
- Use `lambda`, `map` and `filter` on a list of objects.

Earlier lessons used: lambda, map and filter (Day 24), loops (Days 13 to 15), functions (Day 17), files, JSON and error handling (Days 19 to 21), OOP (Days 24 to 27).

## 2. Project brief
The program keeps a list of books. The user can add a book, list all books, borrow a book, return a book and quit. Books stay saved in `library.json` after the program closes. Searching by title ignores capital letters. Two books cannot have the same title.

Run it with `uv run solution.py`. Sample run:

```text
1 Add  2 List  3 Borrow  4 Return  5 Quit
Choice: 1
Title: Gitanjali
Author: Tagore
E-book? (y/n): n
Added

1 Add  2 List  3 Borrow  4 Return  5 Quit
Choice: 1
Title: Godan
Author: Premchand
E-book? (y/n): y
Added

1 Add  2 List  3 Borrow  4 Return  5 Quit
Choice: 3
Title: godan
Borrowed

1 Add  2 List  3 Borrow  4 Return  5 Quit
Choice: 3
Title: Godan
Already borrowed

1 Add  2 List  3 Borrow  4 Return  5 Quit
Choice: 2
1. Gitanjali by Tagore (Book, available)
2. Godan by Premchand (EBook, borrowed)

1 Add  2 List  3 Borrow  4 Return  5 Quit
Choice: 5
Goodbye
```

Run it again and choose 2. The books are still there:

```text
1 Add  2 List  3 Borrow  4 Return  5 Quit
Choice: 2
1. Gitanjali by Tagore (Book, available)
2. Godan by Premchand (EBook, borrowed)

1 Add  2 List  3 Borrow  4 Return  5 Quit
Choice: 5
Goodbye
```

## 3. Build it step by step
Start from `starter.py`. Run the file after each step.

| Step | Write | Checkpoint |
|---|---|---|
| 1 | `__str__`, `to_dict` | `print(Book("Godan", "Premchand"))` shows `Godan by Premchand (Book, available)` |
| 2 | `class EBook(Book)` with `kind` | Printing an `EBook` shows `EBook` in the brackets |
| 3 | `add`, `find` (`filter` and `lambda`), `show` (`map`) | `find("godan")` returns the book. An unknown title returns `None` |
| 4 | `set_available` | Borrowing twice gives `Borrowed`, then `Already borrowed` |
| 5 | `save`, `load` (both use `map`) | `library.json` appears. A missing file causes no error |
| 6 | `add_book`, `change_status` and a dictionary menu in `main` | Your run matches the sample run |

## 4. Common mistakes

### Mistake 1: Saving objects straight to JSON

```python
import json

class Book:
    pass

print(json.dumps([Book()]))
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    print(json.dumps([Book()]))
          ^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/__init__.py", line 231, in dumps
    return _default_encoder.encode(obj)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/encoder.py", line 200, in encode
    chunks = self.iterencode(o, _one_shot=True)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/encoder.py", line 258, in iterencode
    return _iterencode(o, 0)
           ^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/encoder.py", line 180, in default
    raise TypeError(f'Object of type {o.__class__.__name__} '
TypeError: Object of type Book is not JSON serializable
```

Meaning: JSON cannot store your own objects. Convert each one with `to_dict()` first.

### Mistake 2: Forgetting super().__init__

```python
class Book:
    def __init__(self, title):
        self.title = title

class EBook(Book):
    def __init__(self, size):
        self.size = size

print(EBook(5).title)
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 9, in <module>
    print(EBook(5).title)
          ^^^^^^^^^^^^^^
AttributeError: 'EBook' object has no attribute 'title'
```

Meaning: The parent never set `title`. Call `super().__init__(title)` inside the child.

### Mistake 3: Using a wrong dictionary key

```python
item = {"title": "Godan"}
print(item["Title"])
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(item["Title"])
          ~~~~^^^^^^^^^
KeyError: 'Title'
```

Meaning: Keys are case-sensitive. Use the same key in `to_dict()` and `load()`.

### Mistake 4: Calling a method on a missing book

```python
book = None
print(book.title)
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(book.title)
          ^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'title'
```

Meaning: `find()` returned `None`. Check for `None` before you use the book.

### Mistake 5: Saving a map object

```python
import json

print(json.dumps(map(str, [1, 2])))
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(json.dumps(map(str, [1, 2])))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/__init__.py", line 231, in dumps
    return _default_encoder.encode(obj)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/encoder.py", line 200, in encode
    chunks = self.iterencode(o, _one_shot=True)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/encoder.py", line 258, in iterencode
    return _iterencode(o, 0)
           ^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/encoder.py", line 180, in default
    raise TypeError(f'Object of type {o.__class__.__name__} '
TypeError: Object of type map is not JSON serializable
```

Meaning: `map` does not return a list. Use `list(map(...))` before you save.

## 5. Extension challenges
1. (easy) Use `filter` to show the number of available books.
2. Add a menu option to search by author.
3. Add a menu option to remove a book.
4. Store the name of the person who borrowed each book.
5. Add an `AudioBook` child class with a length in minutes.
6. (harder) Move the three classes into `library.py` and import them.

## 6. Recap and preview
- A class holds the data and actions of one thing.
- A child class reuses the parent class.
- `to_dict()` turns an object into data that JSON can store.
- `load()` turns the data back into objects.
- A dictionary can connect each menu choice to a function.

**Preview of Day 30**

You will learn Git, GitHub and your next steps in Python.
