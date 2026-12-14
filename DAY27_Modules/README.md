# Day 27: Modules

## 1. Learning objectives

- Explain what a module is.
- Import your own module.
- Use `from ... import ...`.
- Use `if __name__ == "__main__":`.
- Use standard library modules.

The project uses:

- Functions (Days 17 and 18)
- `import random` (Day 16)

## 2. Project brief

A **module** is a `.py` file whose code other files can use. Put the bill functions in `billing.py` and use them from a second file. Keep both files in one folder.

Sample run:

```text
Total: 450
Each pays: 150.0
```

## 3. Step-by-step build

### Step 1: Write the module

Create `billing.py` with two functions.

```python
def total(prices):
    return sum(prices)

def split(amount, people):
    return round(amount / people, 2)
```

Checkpoint. Expected output:

```text
30
```

### Step 2: Import the module

Write the module name and a dot before the function.

```python
import billing
```

Checkpoint. Expected output:

```text
10
```

### Step 3: Import names

`from` brings one name, so no dot is needed.

```python
from billing import split
```

Checkpoint. Expected output:

```text
33.33
```

### Step 4: Protect the start code

`__name__` is `"__main__"` only when you run this file directly. It is not run when the file is imported.

```python
def main():
    print("Running")

if __name__ == "__main__":
    main()
```

Checkpoint. Expected output:

```text
Running
__main__
```

### Step 5: Standard library

Python comes with many modules.

```python
import math
from datetime import date
```

Checkpoint. Expected output:

```text
5
25 December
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

Meaning: Check the file name and the folder.

### Mistake 2: Missing prefix

```python
import billing
print(total([1]))
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(total([1]))
          ^^^^^
NameError: name 'total' is not defined
```

Meaning: Write `billing.total()`, or use `from billing import total`.

### Mistake 3: Wrong function name

```python
from billing import add
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    from billing import add
ImportError: cannot import name 'add' from 'billing' (billing.py)
```

Meaning: Import a name that the module has.

## 5. Extension challenges

1. Add `add_tip(amount, percent)` to a module and test it.
2. Import a module with a short name.
3. Use `math.sqrt()`.
4. Pick a fixed random number with a seed.
5. Count days between two dates.

### Extension solutions

**1.** Add `add_tip(amount, percent)` to a module and test it.

```python
def add_tip(amount, percent):
    return amount + amount * percent / 100

print(add_tip(200, 10))
```

```text
220.0
```

**2.** Import a module with a short name.

```python
import billing as b
print(b.total([3, 4]))
```

```text
7
```

**3.** Use `math.sqrt()`.

```python
import math
print(math.sqrt(81))
```

```text
9.0
```

**4.** Pick a fixed random number with a seed.

```python
import random
random.seed(1)
print(random.randint(1, 10))
```

```text
3
```

**5.** Count days between two dates.

```python
from datetime import date
print((date(2027, 1, 1) - date(2026, 12, 14)).days)
```

```text
18
```

## 6. Recap and preview

- A module is a `.py` file.
- `import` and `from` load code.
- `__name__` protects start code.

**Preview of Day 28:** Reviewing and debugging code with AI tools.
