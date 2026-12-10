# Day 29: Mini Project 4: Library Manager

## 1. Learning objectives

* Design two classes for one program.
* Change objects to dictionaries and back.
* Save data with JSON and handle a missing file.
* Handle wrong actions with `raise` and `try`.

From earlier lessons you will use:

* Classes (Days 24-26)
* JSON files (Day 21) and error handling (Day 22)
* Menu loops (Days 14, 23)

## 2. Project brief

Build a library manager. The user can add a book, list books, lend a book and take it back. The books are saved in `library.json`. Complete each `TODO` in `starter.py`.

Sample run of `solution.py` (typed answers, one per line: `1`, `Rivers of India`, `R. Sen`, `2`, `3`, `Rivers of India`, `3`, `Rivers of India`, `4`, `Rivers of India`, `2`, `5`). Typed text does not show in this copy of the output:

```text
1 Add  2 List  3 Lend  4 Return  5 Quit
Choose: Title: Author: Added
1 Add  2 List  3 Lend  4 Return  5 Quit
Choose: Rivers of India by R. Sen (available)
1 Add  2 List  3 Lend  4 Return  5 Quit
Choose: Title: Done
1 Add  2 List  3 Lend  4 Return  5 Quit
Choose: Title: Already lent
1 Add  2 List  3 Lend  4 Return  5 Quit
Choose: Title: Done
1 Add  2 List  3 Lend  4 Return  5 Quit
Choose: Rivers of India by R. Sen (available)
1 Add  2 List  3 Lend  4 Return  5 Quit
Choose: Goodbye
```

## 3. Step-by-step build

### 1. The Book class

One object holds one book. `__str__` shows its state.

```python
class Book:
    def __init__(self, title, lent=False):
        self.title = title
        self.lent = lent

    def __str__(self):
        return f"{self.title}: {'lent' if self.lent else 'free'}"

print(Book("Rivers"))
```

Expected output:

```text
Rivers: free
```

### 2. Save as dictionaries

JSON cannot save your own objects. Turn each object into a dictionary, and back after loading.

```python
import json

class Book:
    def __init__(self, title):
        self.title = title

data = [{"title": b.title} for b in [Book("Rivers")]]
text = json.dumps(data)
books = [Book(d["title"]) for d in json.loads(text)]
print(text)
print(books[0].title)
```

Expected output:

```text
[{"title": "Rivers"}]
Rivers
```

### 3. Lend with checks

Raise an error when the action is not allowed. The menu catches it.

```python
lent = True
try:
    if lent:
        raise ValueError("Already lent")
except ValueError as e:
    print(e)
```

Expected output:

```text
Already lent
```

## 4. Common mistakes

### Mistake 1: Saving objects directly

```python
import json

class Book:
    pass

json.dumps([Book()])
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    json.dumps([Book()])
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

Meaning: Convert each object to a dictionary first.

### Mistake 2: Method without self

```python
class Library:
    def save():
        pass

Library().save()
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 5, in <module>
    Library().save()
TypeError: Library.save() takes 0 positional arguments but 1 was given
```

Meaning: Write `def save(self):`.

### Mistake 3: Missing key

```python
data = {"title": "Rivers"}
print(data["author"])
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(data["author"])
          ~~~~^^^^^^^^^^
KeyError: 'author'
```

Meaning: The saved file and the code must use the same keys.

## 5. Extension challenges

1. Show only the books that are available.
2. Search by author.
3. Remove a book.
4. Save the name of the person who has the book.
5. Create `EBook(Book)` that can always be lent.
6. Move the classes to a module named `library_model.py`.

## 6. Recap and preview

* Two classes divide the work.
* Objects become dictionaries for JSON.
* Methods raise errors and the menu handles them.

**Preview of Day 30**

Day 30 is Git, GitHub and next steps: save versions of your code and publish a project.
