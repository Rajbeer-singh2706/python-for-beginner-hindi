# Day 28: Modules and AI Tools for Code Review

## 1. Learning objectives

- Import a module in three ways.
- Use modules from the standard library.
- Create your own module and import it.
- Use `if __name__ == "__main__":`.
- Review code with an AI tool and check its answer.

## 2. Prerequisites

- Functions (Day 17)
- Error handling with `try` and `except`
- Error handling (Day 13 of this list is loops; see the error handling lessons)

## 3. Concepts

### 3.1 What a module is

A **module** is a `.py` file that holds code you can use again. `import` loads it. Use the module name, a dot, then the name you need.

```python
import math

print(math.sqrt(25))
print(math.pi)
```
Output:

```text
5.0
3.141592653589793
```

### 3.2 Three ways to import

`from` takes one name. `as` gives a short name.

```python
import math
from math import ceil
import datetime as dt

print(math.floor(4.9))
print(ceil(4.1))
print(dt.date(2026, 1, 26).month)
```
Output:

```text
4
5
1
```

### 3.3 The standard library

The **standard library** is the set of modules that comes with Python. You do not install them. Examples are `math`, `random`, `datetime`, `csv` and `json`.

```python
from datetime import date

start = date(2026, 12, 1)
end = date(2026, 12, 31)
print((end - start).days)
```
Output:

```text
30
```

### 3.4 Your own module

Save this as `billing.py`. It is in this folder.

```python
TAX_RATE = 5


def add_tax(amount):
    return amount + amount * TAX_RATE / 100


def split_bill(amount, people):
    return round(amount / people, 2)


if __name__ == "__main__":
    print("Testing billing:", add_tax(100))
```

### Use it from another file

Keep both files in the same folder.

```python
import billing

print(billing.add_tax(100))
print(billing.split_bill(1000, 3))
```
Output:

```text
105.0
333.33
```

### 3.5 The __name__ check

Python sets `__name__` to `"__main__"` in the file you run. In an imported file, it is the module name. So the test lines in `billing.py` run with `uv run billing.py`, but not on import.

Output of running `billing.py` directly:

```text
Testing billing: 105.0
```

### 3.6 AI tools for code review

A **code review** means reading code to find problems before others use it. An AI tool can help. It can also be wrong.

1. Run your code first.
2. Say what the code should do.
3. Paste only the needed code. Remove passwords, keys and personal data.
4. Ask for bugs first, then for easier code.
5. Test every change yourself.

```text
Review this Python function for a beginner. It should return the average
of a list of marks. List bugs first. Explain each one in simple words.
Do not rewrite the whole code.
```

## 4. Common mistakes

### Mistake 1: Misspelled module name

```python
import maths
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    import maths
ModuleNotFoundError: No module named 'maths'
```

Meaning: The name is `math`.

### Mistake 2: Missing the module name

```python
import math
print(sqrt(16))
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(sqrt(16))
          ^^^^
NameError: name 'sqrt' is not defined
```

Meaning: Write `math.sqrt(16)`.

### Mistake 3: Importing a name that does not exist

```python
from billing import add_vat
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    from billing import add_vat
ImportError: cannot import name 'add_vat' from 'billing' (billing.py). Did you mean: 'add_tax'?
```

Meaning: Check the spelling inside the module.

### Mistake 4: Your file has the same name as a library module

```python
import random
print(random.randint(1, 6))
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(random.randint(1, 6))
          ^^^^^^^^^^^^^^
AttributeError: module 'random' has no attribute 'randint'
```

Meaning: Rename your `random.py`.

## 5. Exercises

1. (easy) Import `math`. Print the square root of 81.
2. Import only `ceil` from `math`. Print `ceil(7.2)`.
3. Import `math` with the short name `m`. Print `m.floor(9.8)`.
4. Import `date` from `datetime`. Print the year of `date(2026, 12, 25)`.
5. Import `random`. Call `random.seed(1)`, pick a number from 1 to 6 and print whether it is between 1 and 6.
6. Import your `billing` module. Print the total for 200 with tax.
7. Import `split_bill` from `billing`. Split 900 among 4 people.
8. Print `TAX_RATE` from `billing`.
9. Add tax to each amount in `[100, 300]` with `billing`. Print each result.
10. (harder) Catch the error when `split_bill(500, 0)` is called. Print `People must be more than 0`.

Write your answers in `starter.py`. Compare with `solution.py`. Output of `solution.py`:

```text
--- Exercise 1
9.0
--- Exercise 2
8
--- Exercise 3
9
--- Exercise 4
2026
--- Exercise 5
True
--- Exercise 6
210.0
--- Exercise 7
225.0
--- Exercise 8
5
--- Exercise 9
105.0
315.0
--- Exercise 10
People must be more than 0
--- Mini challenge
75.0
0
```

## 6. Mini challenge: Review and fix

1. Run the code below. It gives a wrong average. It gives no error message.
2. Ask a free AI tool to review it. Say what the code should do.
3. Check each suggestion. Keep only what you understand.
4. Fix the code. An empty list must give 0.
5. Run it with `[60, 70, 80, 90]` and with `[]`.

```python
def average(marks):
    total = 0
    for m in marks:
        total = total + m
    return total / 3

print(average([60, 70, 80, 90]))
```

Sample output after the fix:

```text
75.0
0
```

## 7. Recap and preview

- A module is a `.py` file.
- Use `import`, `from` or `as`.
- The `__name__` check keeps test code out of imports.
- Verify every AI suggestion by running the code.

**Preview of Day 29**

Project day 4: build a library manager.
