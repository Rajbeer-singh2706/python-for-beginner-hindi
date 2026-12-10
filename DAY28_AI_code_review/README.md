# Day 28: AI Tools for Code Review

## 1. Learning objectives

* Write a clear review request for an AI tool.
* Check an AI answer by running the code.
* Find logic errors that give no error message.
* Keep private data out of prompts.

From earlier lessons you will use:

* Debugging (Day 08) and learning with AI tools (Day 03)
* Functions and error handling (Days 17, 22)

## 2. Lesson overview

`starter.py` runs without an error but gives wrong results. Find and fix the problems. Use any free AI tool as a reviewer. You decide what to accept. `solution.py` shows one correct version.

A prompt that you can copy:

```text
I am a beginner. Review this Python code. Tell me the problems one by one
and give a hint for each. Do not rewrite the whole program.
Expected result: ...
```

Never paste passwords, API keys, names of real people or phone numbers.

Sample run of `solution.py`:

```text
Total: 500
To pay: 450.0
Top: Asha
```

## 3. Concepts

### 1. Read the code first

Before you ask, write what the code should do. Then run it and compare.

```python
def average(marks):
    return sum(marks) / (len(marks) - 1)

print("Expected 70, got", average([60, 70, 80]))
```

Expected output:

```text
Expected 70, got 105.0
```

### 2. Test with edge cases

An **edge case** is an unusual input, such as an empty list. AI answers often miss these.

```python
def average(marks):
    if not marks:
        return 0
    return sum(marks) / len(marks)

print(average([60, 70, 80]))
print(average([]))
```

Expected output:

```text
70.0
0
```

### 3. Check the AI answer

Use `assert` to test a function. `assert` stops the program if the condition is `False`.

```python
def passed(marks):
    return marks >= 40

assert passed(40)
assert not passed(39)
print("All tests passed")
```

Expected output:

```text
All tests passed
```

## 4. Common mistakes

### Mistake 1: A wrong condition

```python
def passed(marks):
    return marks > 40

print(passed(40))
```

This code gives no error message. It shows:

```text
False
```

Meaning: 40 should pass. Use `>=`.

### Mistake 2: A failed test

```python
def double(n):
    return n + 2

assert double(5) == 10
```

Error message:

```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    assert double(5) == 10
           ^^^^^^^^^^^^^^^
AssertionError
```

Meaning: The test shows the bug. Use `n * 2`.

### Mistake 3: Changing the list you loop over

```python
nums = [2, 4, 5]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)
print(nums)
```

This code gives no error message. It shows:

```text
[4, 5]
```

Meaning: Removing items skips the next one. Build a new list.

## 5. Practice tasks

1. Add tests for an empty cart.
2. Ask the AI to explain one line that you did not understand, then check the explanation.
3. Ask for better variable names and decide which ones to keep.
4. Add docstrings and ask the AI to review them.
5. Review your Day 23 contact book with the same prompt.
6. Write one case where the AI suggestion was wrong and why.

## 6. Recap and preview

* Say what the code should do.
* Treat an AI answer as a suggestion.
* Test with normal values and edge cases.
* Keep private data out of prompts.

**Preview of Day 29**

Day 29 is Mini project 4: a library manager with classes and a JSON file.
