# Day 23: Project 3: Contact Book

## 1. Learning objectives

- Build a program in small steps.
- Save data to a JSON file.
- Handle wrong input.
- Organise code with functions.

The project uses:

- Dictionaries (Day 12)
- Functions (Days 17 and 18)
- Files and JSON (Days 20 and 21)
- Error handling (Day 22)

## 2. Project brief

Make a contact book with a menu: add, find, list and quit. Contacts are saved in `contacts.json`. A phone number must have digits only.

Sample run (typed values: `1`, `Asha`, `98100`, `2`, `Asha`, `3`, `4`):

```text
1 Add, 2 Find, 3 List, 4 Quit: Name: Phone: Saved Asha
1 Add, 2 Find, 3 List, 4 Quit: Name: 98100
1 Add, 2 Find, 3 List, 4 Quit: Asha: 98100
1 Add, 2 Find, 3 List, 4 Quit: Bye
```

## 3. Step-by-step build

### Step 1: Load and save

Write two functions for the file.

```python
import json

def load_contacts():
    try:
        with open("contacts.json") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

def save_contacts(contacts):
    with open("contacts.json", "w") as file:
        json.dump(contacts, file)
```

Checkpoint. Expected output:

```text
{'Om': '99'}
```

### Step 2: Check the phone

Accept digits only.

```python
def is_valid(name, phone):
    return bool(name.strip()) and phone.isdigit()
```

Checkpoint. Expected output:

```text
True
False
```

### Step 3: Find and list

Use `get()` and a sorted loop.

```python
contacts = {"Ravi": "22", "Asha": "11"}

def list_contacts(contacts):
    for name, phone in sorted(contacts.items()):
        print(f"{name}: {phone}")
```

Checkpoint. Expected output:

```text
Asha: 11
Ravi: 22
Not found
```

### Step 4: Add the menu

A `while True` loop calls the functions until the user types `4`. See `solution.py`.

```python
while True:
    choice = "4"  # use input() in your program
    if choice == "4":
        print("Bye")
        break
```

Checkpoint. Expected output:

```text
Bye
Menu closed
```

## 4. Common mistakes

### Mistake 1: Number as choice

```python
choice = "1"
if choice == 1:
    print("add")
else:
    print("no match")
```

This code gives no error message.

```text
no match
```

Meaning: `input()` gives a string. Compare with `"1"`.

### Mistake 2: Missing key

```python
contacts = {}
print(contacts["Om"])
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(contacts["Om"])
          ~~~~~~~~^^^^^^
KeyError: 'Om'
```

Meaning: Use `contacts.get("Om")`.

## 5. Extension challenges

1. Delete a contact.
2. Search by part of a name.
3. Ask before replacing a contact.
4. Export to CSV.
5. Store phone and city.

### Extension solutions

**1.** Delete a contact.

```python
contacts = {"Om": "99"}
contacts.pop("Om", None)
print(contacts)
```

```text
{}
```

**2.** Search by part of a name.

```python
contacts = {"Asha": "1", "Ravi": "2"}
for name in contacts:
    if "sh" in name.lower():
        print(name)
```

```text
Asha
```

**3.** Ask before replacing a contact.

```python
contacts = {"Om": "99"}
if "Om" in contacts:
    print("Om exists. Replace?")
```

```text
Om exists. Replace?
```

**4.** Export to CSV.

```python
import csv
contacts = {"Om": "99"}
with open("out.csv", "w", newline="") as f:
    csv.writer(f).writerows(contacts.items())
print(open("out.csv").read())
```

```text
Om,99
```

**5.** Store phone and city.

```python
contacts = {"Om": {"phone": "99", "city": "Agra"}}
print(contacts["Om"]["city"])
```

```text
Agra
```

## 6. Recap and preview

- Functions keep the program clear.
- JSON saves the data.
- Validation and `try` stop crashes.

**Preview of Day 24:** OOP, Part 1: classes and objects.
