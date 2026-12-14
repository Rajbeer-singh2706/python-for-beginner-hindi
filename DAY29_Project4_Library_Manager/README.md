# Day 29: Project 4: Library Manager

## 1. Learning objectives

- Design a program with classes.
- Save objects as JSON.
- Load objects back.
- Issue a book only once.

The project uses:

- OOP (Days 24 to 26)
- JSON (Day 21)
- Error handling (Day 22)
- Modules (Day 27)

## 2. Project brief

Build a library with a `Book` class and a `Library` class. It adds, issues and shows books, and saves them in `library.json`. `Book(**item)` passes each dictionary key as a named value (keyword arguments).

Sample run:

```text
True
False
Godan by Premchand (issued)
Gitanjali by Tagore (available)
```

## 3. Step-by-step build

### Step 1: The Book class

Store the title and a status.

```python
class Book:
    def __init__(self, title):
        self.title = title
        self.available = True
```

Checkpoint. Expected output:

```text
True
```

### Step 2: Dictionaries and back

`**` unpacks a dictionary into named values.

```python
class Book:
    def __init__(self, title):
        self.title = title
        self.available = True
```

Checkpoint. Expected output:

```text
Gaban
```

### Step 3: Issue a book

Change the status only when the book is available.

```python
class Book:
    def __init__(self, title):
        self.title = title
        self.available = True

def issue(book):
    if book.available:
        book.available = False
        return True
    return False
```

Checkpoint. Expected output:

```text
True
False
```

### Step 4: Save the list

Convert every object before `json.dump()`.

```python
import json
```

Checkpoint. Expected output:

```text
[{"title": "Gaban"}]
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
  File "main.py", line 5, in <module>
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

Meaning: Use `to_dict()` first.

### Mistake 2: Wrong key names

```python
class Book:
    def __init__(self, title):
        self.title = title

Book(**{"name": "Gaban"})
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 5, in <module>
    Book(**{"name": "Gaban"})
TypeError: Book.__init__() got an unexpected keyword argument 'name'
```

Meaning: The keys must match the parameter names.

## 5. Extension challenges

1. Return a book.
2. Search by author.
3. Count available books.
4. Refuse an empty title.
5. Make an `EBook` child class.

### Extension solutions

**1.** Return a book.

```python
class Book:
    def __init__(self, title):
        self.title = title
        self.available = True

b = Book("Gaban")
b.available = False
b.available = True
print(b.available)
```

```text
True
```

**2.** Search by author.

```python
books = [("Godan", "Premchand"), ("Gitanjali", "Tagore")]
print([t for t, a in books if a == "Tagore"])
```

```text
['Gitanjali']
```

**3.** Count available books.

```python
status = [True, False, True]
print(status.count(True))
```

```text
2
```

**4.** Refuse an empty title.

```python
title = "  "
if not title.strip():
    print("Title needed")
```

```text
Title needed
```

**5.** Make an `EBook` child class.

```python
class Book:
    kind = "paper"
class EBook(Book):
    kind = "digital"
print(EBook().kind)
```

```text
digital
```

## 6. Recap and preview

- Classes hold data and actions.
- JSON keeps the books.
- Test each step.

**Preview of Day 30:** Git, GitHub and next steps.
