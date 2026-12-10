# Day 23: Mini Project 3: Contact Book

## 1. Learning objectives

* Build a program with a menu.
* Split a program into small functions.
* Save data to a JSON file and load it again.
* Handle a missing file with `try` and `except`.

From earlier lessons you will use:

* Dictionaries (Day 12) and `while` loops (Day 14)
* Functions (Days 17-18) and strings (Day 19)
* JSON files (Day 21) and error handling (Day 22)

## 2. Project brief

Build a contact book. The user can add, list, search and delete contacts. The contacts are saved in `contacts.json`, so they are still there the next time the program runs.

Run `python starter.py` or `uv run starter.py`. Complete each `TODO`.

Sample run of `solution.py` (typed answers, one per line: `1`, `asha kumari`, `9876500000`, `2`, `3`, `ash`, `4`, `Asha Kumari`, `2`, `5`). Typed text does not show in this copy of the output:

```text
1 Add  2 List  3 Search  4 Delete  5 Quit
Choose: Name: Phone: Saved Asha Kumari
1 Add  2 List  3 Search  4 Delete  5 Quit
Choose: Asha Kumari: 9876500000
1 Add  2 List  3 Search  4 Delete  5 Quit
Choose: Search: Asha Kumari: 9876500000
1 Add  2 List  3 Search  4 Delete  5 Quit
Choose: Name: Deleted Asha Kumari
1 Add  2 List  3 Search  4 Delete  5 Quit
Choose: No contacts
1 Add  2 List  3 Search  4 Delete  5 Quit
Choose: Goodbye
```

## 3. Step-by-step build

### 1. Load and save

Write `load_contacts()` and `save_contacts()`. A missing file gives an empty dictionary.

```python
import json

def load(filename):
    try:
        with open(filename) as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

contacts = load("contacts.json")
print(contacts)
```

Expected output:

```text
{}
```

### 2. Add a contact

Clean the name with `strip()` and `title()`. Accept digits only for the phone.

```python
contacts = {}
name = "  asha kumari ".strip().title()
phone = "9876500000"
if phone.isdigit():
    contacts[name] = phone
print(contacts)
```

Expected output:

```text
{'Asha Kumari': '9876500000'}
```

### 3. Search

Keep the names that contain the typed text. Compare in lower case.

```python
contacts = {"Asha": "111", "Ravi": "222"}
text = "as"
found = {n: p for n, p in contacts.items() if text in n.lower()}
print(found)
```

Expected output:

```text
{'Asha': '111'}
```

### 4. Delete and menu

Check with `in` before you delete. A `while True` loop shows the menu until the user quits.

```python
contacts = {"Asha": "111"}
name = "Asha"
if name in contacts:
    del contacts[name]
print(contacts)
```

Expected output:

```text
{}
```

## 4. Common mistakes

### Mistake 1: Deleting a missing name

```python
contacts = {"Asha": "111"}
del contacts["Ravi"]
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    del contacts["Ravi"]
        ~~~~~~~~^^^^^^^^
KeyError: 'Ravi'
```

Meaning: Check `if name in contacts` before you delete.

### Mistake 2: Saving to a file in read mode

```python
open("c.json", "w").close()
with open("c.json") as f:
    f.write("{}")
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    f.write("{}")
io.UnsupportedOperation: not writable
```

Meaning: Open the file with `"w"` when you save.

### Mistake 3: Comparing text with a number

```python
choice = "1"
if choice == 1:
    print("Add")
else:
    print("Choose 1 to 5")
```

This code gives no error message. It shows:

```text
Choose 1 to 5
```

Meaning: `input()` gives a string. Compare with `"1"`.

## 5. Extension challenges

1. Show how many contacts there are in the menu.
2. List the contacts in alphabetical order with `sorted()`.
3. Ask "Are you sure?" before a delete.
4. Add an edit option that changes a phone number.
5. Store an email address and a city for each contact.
6. Export the contacts to a CSV file.

## 6. Recap and preview

* A menu loop calls one function for each choice.
* JSON keeps the contacts between runs.
* `try` handles the first run, when there is no file.

**Preview of Day 24**

Day 24 is Object-oriented programming, Part 1: classes, objects, `__init__`, attributes and methods.
