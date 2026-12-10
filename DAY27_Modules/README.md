# Day 27: Modules

## 1. Learning objectives

* Explain what a module is.
* Create your own module and import it.
* Use `from ... import` and `as`.
* Use `if __name__ == "__main__":`.

From earlier lessons you will use:

* Functions and docstrings (Days 17-18)
* `import random`, `csv` and `json` (Days 16, 21)

## 2. Lesson overview

A **module** is a `.py` file whose code can be used in another file. This folder has one module, `billing.py`. Keep it next to `solution.py` and `starter.py`. Run a file with `uv run solution.py`.

Sample run of `solution.py`:

```text
Total: 250
With tax: 262.5
```

## 3. Concepts

### 1. Import your own module

`import billing` loads `billing.py`. Use the module name, a dot and the function name.

```python
import billing

print(billing.total([100, 50]))
print(billing.add_tax(200))
```

Expected output:

```text
150
210.0
```

### 2. Import selected names

`from ... import` takes only the names you need. `as` gives a shorter name.

```python
from billing import add_tax, TAX_PERCENT
import billing as bl

print(add_tax(100))
print(TAX_PERCENT)
print(bl.total([1, 2, 3]))
```

Expected output:

```text
105.0
5
6
```

### 3. Standard modules

Python includes many modules. This is the **standard library**.

```python
import math
from datetime import date

print(math.sqrt(81))
print(math.ceil(4.2))
print(date(2026, 1, 31).strftime("%d %B %Y"))
```

Expected output:

```text
9.0
5
31 January 2026
```

### 4. The __name__ check

`__name__` is `"__main__"` when you run a file directly. When you import it, `__name__` is the module name. So the test lines in `billing.py` run only with `uv run billing.py`.

```python
import billing

print(__name__)
print(billing.__name__)
```

Expected output:

```text
__main__
billing
```

## 4. Common mistakes

### Mistake 1: Wrong module name

```python
import biling
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    import biling
ModuleNotFoundError: No module named 'biling'
```

Meaning: Check the spelling of the file name.

### Mistake 2: Name not in the module

```python
from billing import discount
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    from billing import discount
ImportError: cannot import name 'discount' from 'billing' (billing.py)
```

Meaning: `billing.py` has no `discount`. Check the names in the file.

### Mistake 3: Missing module prefix

```python
import billing

print(total([1, 2]))
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(total([1, 2]))
          ^^^^^
NameError: name 'total' is not defined
```

Meaning: Write `billing.total(...)`, or use `from billing import total`.

## 5. Practice tasks

1. Add `discount(amount, percent)` to `billing.py` and use it.
2. Create `text_tools.py` with a function that cleans a name.
3. Import one function with `from ... import ... as ...`.
4. Use `math.floor()` to remove the paise from a bill.
5. Print today's date on the bill with `date.today()`.
6. Move the load and save code of your contact book into `storage.py`.

## 6. Recap and preview

* A module is a `.py` file.
* `import` loads it and `from` takes selected names.
* The standard library has ready tools.
* The `__name__` check protects test code.

**Preview of Day 28**

Day 28 is AI tools for code review: ask for a review, check the answer and fix the code yourself.
