# Day 28: Reviewing and Debugging Code with AI Tools

## 1. Learning objectives

- Test code before asking for help.
- Write a clear review prompt.
- Check an AI answer by running it.
- Keep private data out of prompts.

The project uses:

- Using AI tools (Day 03)
- Debugging (earlier lessons)
- Error handling (Day 22)

## 2. Project brief

`starter.py` has two bugs. It crashes for an empty list, and it gives a wrong grade. Find them yourself first. Then ask any free AI tool for a review. Run every suggestion before you keep it. Never send passwords, keys or personal data.

Sample run:

```text
85.0 -> A
0 -> C
```

## 3. Step-by-step build

### Step 1: Write test values

Decide the correct result before you run the code.

```python
tests = [([80, 90], 85), ([], 0)]
```

Checkpoint. Expected output:

```text
[80, 90] should give 85
[] should give 0
```

### Step 2: Ask for a review

Give the code, the expected result and the real result. Example prompt: *I am a beginner. average([80, 90]) gives 84.0, but I expect 85. Explain why. Do not rewrite the whole program.*

```python
def average(marks):
    return sum(marks) / len(marks) - 1
```

Checkpoint. Expected output:

```text
84.0
```

### Step 3: Check the answer

Change one thing and run the tests again.

```python
def average(marks):
    if not marks:
        return 0
    return sum(marks) / len(marks)
```

Checkpoint. Expected output:

```text
85.0
0
```

### Step 4: Check the order

The stricter condition comes first.

```python
def grade(score):
    if score >= 80:
        return "A"
    elif score >= 60:
        return "B"
    return "C"
```

Checkpoint. Expected output:

```text
A B C
```

## 4. Common mistakes

### Mistake 1: Trusting a method that does not exist

```python
marks = [1, 2]
print(marks.average())
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(marks.average())
          ^^^^^^^^^^^^^
AttributeError: 'list' object has no attribute 'average'
```

Meaning: An AI tool can invent names. Run the code.

### Mistake 2: Testing only one value

```python
def is_adult(age):
    return age > 18

print(is_adult(30))
print(is_adult(18))
```

This code gives no error message.

```text
True
False
```

Meaning: Test the limit values too. Use `>=`.

## 5. Extension challenges

1. Add a test with `assert`.
2. Find and fix an off-by-one error.
3. Ask for better names, then apply them.
4. Add error handling for text input.
5. Use `print()` to trace a loop.

### Extension solutions

**1.** Add a test with `assert`.

```python
def double(x):
    return x * 2
assert double(4) == 8
print("passed")
```

```text
passed
```

**2.** Find and fix an off-by-one error.

```python
print(list(range(1, 5 + 1)))
```

```text
[1, 2, 3, 4, 5]
```

**3.** Ask for better names, then apply them.

```python
price, quantity = 40, 3
total_cost = price * quantity
print(total_cost)
```

```text
120
```

**4.** Add error handling for text input.

```python
try:
    print(int("abc"))
except ValueError:
    print("Enter a number")
```

```text
Enter a number
```

**5.** Use `print()` to trace a loop.

```python
total = 0
for n in [2, 3]:
    total += n
    print(n, total)
```

```text
2 2
3 5
```

## 6. Recap and preview

- Test first.
- Ask clear questions.
- Verify every answer.
- Protect private data.

**Preview of Day 29:** Project day: a library manager.
