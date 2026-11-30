# **Day 09: Mini Project 1: Bill Splitter and Grade Calculator**

**Phase 2: Python basics** | Time: 1.5 to 2 hours

## 1. Learning objectives and what the project uses

By the end of this project, you will be able to:

- Combine variables, data types, input and output in one working program.
- Use `if`, `elif` and `else` to choose between actions.
- Use `and` and `or` to check more than one condition.
- Check user input before you use it.
- Test your program with normal and wrong input, and fix the errors you find.

This project uses ideas from earlier lessons:

| Earlier lesson | Used in this project |
|---|---|
| Variables and data types | `str`, `int` and `float` values |
| `input()` and `print()` | Reading from the user and showing results |
| Type conversion | `float(...)` and `int(...)` |
| f-strings | Building the output lines |
| Control flow | `if`, `elif`, `else`, `and`, `or` |
| Debugging | Reading error messages and fixing code |

New in this file: the format `:.2f` inside an f-string. It shows a number with exactly two digits after the decimal point. For example, `f"{330:.2f}"` gives `330.00`.

## 2. Project brief and expected behavior

You will write one program with two tools. The user picks a tool from a menu.

**Tool 1: Bill splitter.** The program asks for the bill amount, the tip percent and the number of people. It then shows the tip, the total and the amount each person pays.

**Tool 2: Grade calculator.** The program asks for a student name and marks in three subjects (Maths, Science, English), each out of 100. It then shows the total, the percentage, a grade and a pass or fail result.

Rules:

- A bill or a tip cannot be negative. The number of people must be at least 1.
- Each mark must be between 0 and 100.
- If the user types anything other than 1 or 2 in the menu, show an error message.

Grade table:

| Percentage | Grade |
|---|---|
| 90 or more | A |
| 75 to 89.99 | B |
| 60 to 74.99 | C |
| 40 to 59.99 | D |
| Below 40 | F |

The result is "Pass" when the percentage is 40 or more. Otherwise, the result is "Fail".

**Sample run 1: bill splitter**

```text
=== Mini Project 1 ===
1. Bill splitter
2. Grade calculator
Choose 1 or 2: 1

--- Bill Splitter ---
Bill amount: 1200
Tip percent: 10
Number of people: 4

Tip: 120.00
Total: 1320.00
Each person pays: 330.00
```

**Sample run 2: grade calculator**

```text
=== Mini Project 1 ===
1. Bill splitter
2. Grade calculator
Choose 1 or 2: 2

--- Grade Calculator ---
Student name: Asha
Marks in Maths (out of 100): 78
Marks in Science (out of 100): 85
Marks in English (out of 100): 92

Student: Asha
Total: 255.00 out of 300
Percentage: 85.00
Grade: B
Result: Pass
```

**Sample run 3: wrong input**

```text
=== Mini Project 1 ===
1. Bill splitter
2. Grade calculator
Choose 1 or 2: 1

--- Bill Splitter ---
Bill amount: 1200
Tip percent: 10
Number of people: 0
Error: bill and tip cannot be negative, and people must be at least 1.
```

## 3. Step-by-step build

Open `starter.py`. It has the menu structure and a `TODO` comment for each step. Replace the `TODO` lines with your code. Run the file after every step. Use the checkpoints to confirm that your step works.

The file `solution.py` has the full answer. Look at it only after you have tried each step.

### Step 1: The menu

The starter file already has this part. Run it and type `1`. Then run it again and type `2`.

```python
print("=== Mini Project 1 ===")
print("1. Bill splitter")
print("2. Grade calculator")
choice = input("Choose 1 or 2: ")
```

The value of `choice` is a string, even when the user types a digit. So the program compares it with the strings `"1"` and `"2"`, not with numbers.

**Checkpoint 1.** When you type `1`, the program prints `--- Bill Splitter ---`. When you type `2`, it prints `--- Grade Calculator ---`. When you type `3`, it prints the error message.

### Step 2: Bill splitter, read the inputs

Inside the `if choice == "1":` block, replace the first three `TODO` lines with this code:

```python
bill = float(input("Bill amount: "))
tip_percent = float(input("Tip percent: "))
people = int(input("Number of people: "))
```

`input()` always returns a string. `float()` and `int()` change it to a number, so that you can do arithmetic with it. A bill can have decimals, so it uses `float`. The number of people is a whole number, so it uses `int`.

**Checkpoint 2.** Add `print(bill, tip_percent, people)` below these lines. Run the program with the inputs `1`, `1200`, `10`, `4`. The output is:

```text
1200.0 10.0 4
```

Remove the extra `print` line when the checkpoint passes.

### Step 3: Bill splitter, check the inputs

Add an `if` statement that finds wrong values. Put the calculation in the `else` part. For now, use `print("inputs are valid")` in the `else` part.

```python
if bill < 0 or tip_percent < 0 or people < 1:
    print("Error: bill and tip cannot be negative, and people must be at least 1.")
else:
    print("inputs are valid")
```

`or` is true when at least one of the conditions is true. So the error shows if any one value is wrong.

This check also protects the next step. If `people` is 0, the division `total / people` fails with a `ZeroDivisionError`.

**Checkpoint 3.** With `1200`, `10`, `4`, the program prints `inputs are valid`. With `1200`, `10`, `0`, it prints the error message.

### Step 4: Bill splitter, calculate and print

Replace `print("inputs are valid")` with the calculation:

```python
tip_amount = bill * tip_percent / 100
total = bill + tip_amount
share = total / people

print()
print(f"Tip: {tip_amount:.2f}")
print(f"Total: {total:.2f}")
print(f"Each person pays: {share:.2f}")
```

Also remove the line `pass` from the starter file in the bill splitter block.

**Checkpoint 4.** With `1200`, `10`, `4`, the output is:

```text
Tip: 120.00
Total: 1320.00
Each person pays: 330.00
```

Try a second test: bill `850.50`, tip `5`, people `3`. The expected output is:

```text
Tip: 42.52
Total: 893.02
Each person pays: 297.68
```

### Step 5: Grade calculator, read the inputs

Inside the `elif choice == "2":` block, add:

```python
name = input("Student name: ")
maths = float(input("Marks in Maths (out of 100): "))
science = float(input("Marks in Science (out of 100): "))
english = float(input("Marks in English (out of 100): "))
```

The name stays a string. The marks use `float`, because a mark can have decimals, such as 78.5.

**Checkpoint 5.** Add `print(name, maths, science, english)`. With `Asha`, `78`, `85`, `92`, the output is:

```text
Asha 78.0 85.0 92.0
```

Remove the extra `print` line when the checkpoint passes.

### Step 6: Grade calculator, check the marks

Each mark must be from 0 to 100. Use `or` to find a wrong mark. Check all three marks in one condition:

```python
if maths < 0 or maths > 100 or science < 0 or science > 100 or english < 0 or english > 100:
    print("Error: each mark must be between 0 and 100.")
else:
    print("marks are valid")
```

**Checkpoint 6.** With `78`, `85`, `92`, the program prints `marks are valid`. With `78`, `135`, `92`, it prints the error message.

### Step 7: Grade calculator, calculate, grade and print

Replace `print("marks are valid")` with this code:

```python
total = maths + science + english
percentage = total / 3

if percentage >= 90:
    grade = "A"
elif percentage >= 75:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "F"

if percentage >= 40:
    result = "Pass"
else:
    result = "Fail"

print()
print(f"Student: {name}")
print(f"Total: {total:.2f} out of 300")
print(f"Percentage: {percentage:.2f}")
print(f"Grade: {grade}")
print(f"Result: {result}")
```

Python checks the `if` and `elif` conditions from top to bottom. It runs the first block whose condition is true and skips the rest. This is why the order matters. Start with the highest grade.

**Checkpoint 7.** With `Asha`, `78`, `85`, `92`, the output is:

```text
Student: Asha
Total: 255.00 out of 300
Percentage: 85.00
Grade: B
Result: Pass
```

Also test `Ravi`, `30`, `35`, `38`. The expected output is:

```text
Student: Ravi
Total: 103.00 out of 300
Percentage: 34.33
Grade: F
Result: Fail
```

### Step 8: Final tests

Run your complete program with each row of this table. Compare the result with the expected result.

| Menu | Inputs | Expected result |
|---|---|---|
| 1 | 1200, 10, 4 | Each person pays: 330.00 |
| 1 | 0, 0, 1 | Each person pays: 0.00 |
| 1 | -50, 10, 2 | Error message |
| 1 | 500, 10, 0 | Error message |
| 2 | Asha, 78, 85, 92 | Grade B, Pass |
| 2 | Ravi, 30, 35, 38 | Grade F, Fail |
| 2 | Meera, 90, 95, 100 | Grade A, Pass |
| 2 | Ravi, 30, 135, 38 | Error message |
| 3 | (none) | Menu error message |

If a row fails, read the error message from the bottom. Then check the matching step above.

## 4. Common mistakes

Read an error message from the bottom line to the top. The last line tells you the type of the error and what went wrong. The lines above it show where it happened. The code blocks below show broken code on purpose.

### Mistake 1: Forgetting to convert the input

```python
bill = input("Bill amount: ")
tip_percent = input("Tip percent: ")
tip_amount = bill * tip_percent / 100
```

```text
TypeError: can't multiply sequence by non-int of type 'str'
```

Meaning: `input()` returns strings. You cannot multiply one string by another string. Fix: use `float(input(...))`.

### Mistake 2: Using `=` instead of `==` in a condition

```python
if choice = "1":
    print("Bill splitter")
```

```text
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

Meaning: `=` stores a value in a variable. `==` compares two values. Fix: write `if choice == "1":`.

### Mistake 3: Missing colon after the condition

```python
if choice == "1"
    print("Bill splitter")
```

```text
SyntaxError: expected ':'
```

Meaning: every `if`, `elif` and `else` line must end with a colon. Fix: add `:` at the end of the line.

### Mistake 4: Typing text where a number is expected

```python
people = int(input("Number of people: "))
```

If the user types `four`, the error is:

```text
ValueError: invalid literal for int() with base 10: 'four'
```

Meaning: `int()` cannot change the text `four` into a number. Fix: type digits only, such as `4`. In this project, you do not handle this error in code. You will learn how to handle it in the error handling lesson.

### Mistake 5: Dividing by zero

```python
total = 100
people = 0
print(total / people)
```

```text
ZeroDivisionError: division by zero
```

Meaning: you cannot divide by 0. Fix: check that `people` is at least 1 before you divide. Step 3 of this project does this.

### Mistake 6: Wrong order of `elif` conditions

```python
if percentage >= 40:
    grade = "D"
elif percentage >= 60:
    grade = "C"
elif percentage >= 75:
    grade = "B"
elif percentage >= 90:
    grade = "A"
```

This code gives no error message. The wrong result is that every percentage from 40 up gives grade D, even 95. Meaning: Python stops at the first true condition. Fix: put the highest limit first, as in Step 7.

## 5. Extension challenges

Do these in a copy of `solution.py`. They are ordered from easy to hard. You may use only what you have learned so far.

1. **(easy)** In the bill splitter, also print the original bill before the tip. Use the line `Bill: 1200.00` as the format.
2. **(easy)** In the grade calculator, print the percentage with no decimals. Use `:.0f` in place of `:.2f`.
3. **(easy)** Add a fourth subject, Hindi. Change the total to "out of 400" and divide by 4.
4. **(medium)** In the bill splitter, ask for a discount percent. Apply the discount to the bill first. Then add the tip to the discounted bill.
5. **(medium)** In the grade calculator, print a message after the result: "Excellent work" for grade A, "Good work" for B or C, and "Keep practicing" for D or F.
6. **(hard)** Change the pass rule. A student passes only when the percentage is 40 or more **and** each subject mark is 33 or more. Use `and` to join the conditions.
7. **(hard)** Add a third menu option, "3. Tip helper". The user types a bill amount. The program shows the tip amount for 5%, 10% and 15%.

## 6. Recap and preview

**Recap**

- You built one program from variables, input, type conversion, f-strings and `if`, `elif`, `else`.
- You used `and` and `or` to check more than one condition.
- You checked user input before you used it, to avoid wrong results and a `ZeroDivisionError`.
- You tested with normal and wrong input, and you read error messages from the bottom.

**Preview of Day 10**

Today, each mark needed its own variable. This is slow when you have many values. On Day 10, you start the topic of data structures. You will learn how to keep many values together in one place.
