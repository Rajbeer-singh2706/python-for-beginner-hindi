# Day 16: Mini project 2: number guessing game and expense tracker

## 1. Learning objectives
By the end of this project, you will be able to:

- Build two programs that repeat until the user is done
- Pick a random number with the `random` module
- Store data in lists, tuples and dictionaries
- Add up totals with a loop

This project uses: input and types (Days 04-05), conditions (Days 06-07), lists, tuples and dictionaries (Days 10-12), loops (Days 13-15).

New today: `import random` loads a **module** (a file of ready-made Python code). `random.randint(1, 100)` gives a whole number from 1 to 100. Both ends are included.

## 2. Project brief
**Guessing game:** the computer picks a number from 1 to 100. The user has 7 attempts. After each guess, the program says "Too low", "Too high" or "Correct".

Sample run (your secret number will be different):

```text
Guess a number from 1 to 100.
Your guess: 50
Too high
Your guess: 25
Too low
Your guess: 42
Correct! You used 3 attempts.
Your guesses: [50, 25, 42]
```

**Expense tracker:** a menu lets the user add expenses, list them and see totals for each category. The data is lost when the program closes.

```text
1. Add  2. List  3. Totals  4. Quit
Choose: 1
Category: food
Amount: 120
Saved.

1. Add  2. List  3. Totals  4. Quit
Choose: 1
Category: bus
Amount: 40
Saved.

1. Add  2. List  3. Totals  4. Quit
Choose: 3
food: 120.00
bus: 40.00
All: 160.00

1. Add  2. List  3. Totals  4. Quit
Choose: 4
Goodbye.
```

## 3. Step-by-step build
Open a starter file. After each step, run it with `uv run <file name>`.

### Guessing game (`guessing_game_starter.py`)
1. Print the welcome message. **Checkpoint:** you see `Guess a number from 1 to 100.`
2. Add `while len(guesses) < max_attempts:`. Inside it, ask for a number with `int(input(...))` and append it to `guesses`. **Checkpoint:** the program asks 7 times, then stops.
3. Compare `guess` with `secret` using `if`, `elif`, `else`. **Checkpoint:** you see `Too low` or `Too high`.
4. Create `won = False` before the loop. When the guess is correct, set `won = True` and use `break`. **Checkpoint:** the loop stops on a correct guess.
5. After the loop, use `won` to print the result. Then print `guesses`. **Checkpoint:** you see your list of guesses.

Tip: add `print(secret)` while testing. Remove it later.

### Expense tracker (`expense_tracker_starter.py`)
1. Write `while True:`, print the menu and read `choice`. Add `break` for `"4"`. **Checkpoint:** typing `4` ends the program.
2. For `"1"`, read the category and the amount. Append `(category, amount)`. **Checkpoint:** you see `Saved.`
3. For `"2"`, loop with `for category, amount in expenses:`. **Checkpoint:** each expense is on its own line, such as `food: 120.00`.
4. For `"3"`, start with `totals = {}`. Use `totals.get(category, 0) + amount`. **Checkpoint:** two `food` expenses show as one total.
5. Add an `else` for other choices. **Checkpoint:** typing `9` shows `Choose 1, 2, 3 or 4.`

Type categories the same way each time. `Food` and `food` are two different categories.

## 4. Common mistakes
### Mistake 1: forgetting `int()`

```python
guess = input("Your guess: ")
if guess < 50:
    print("Too low")
```

```text
TypeError: '<' not supported between instances of 'str' and 'int'
```

Meaning: `input()` gives text. Use `int(input(...))`.

### Mistake 2: forgetting `import random`

```python
secret = random.randint(1, 100)
```

```text
NameError: name 'random' is not defined. Did you forget to import 'random'?
```

Meaning: write `import random` at the top of the file.

### Mistake 3: typing a word for an amount

```python
amount = float(input("Amount: "))
```

If you type `ten`:

```text
ValueError: could not convert string to float: 'ten'
```

Meaning: type digits, such as `10`. You will learn to handle this error in a later lesson.

## 5. Extension challenges
1. (easy) Change the game to use numbers from 1 to 50 with 5 attempts.
2. Show the number of attempts left after each wrong guess.
3. If the user repeats a guess, say so. Do not count it again.
4. Add a menu choice that shows the largest expense.
5. (harder) Add a menu choice that deletes an expense by its number.
6. (harder) Ask "Play again?" and count the games won.

## 6. Recap and preview
- `random.randint()` picks a number.
- `while` with `break` repeats until a goal is reached.
- A list of tuples stores records. A dictionary adds up totals.

**Preview of Day 17**

Next, you will start functions. You will write your own named blocks of code with `def`, give them values and get results back.
